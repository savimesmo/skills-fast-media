"""Faixa por pessoa usando o AUDIO ORIGINAL (48 kHz), sem passar pelo separador de IA.

Quem fala quando vem do pyannote community-1; cada faixa e o audio original recortado
nos trechos daquela pessoa, com margem generosa e fades curtos (nao corta inicio/fim de palavra).
Trechos de crosstalk ficam nas faixas de todas as pessoas que falam ali.

Saidas em <out>/3_original_separado/SPEAKER_xx.mp3  (e falantes_original.json)
Com --nivelar: tambem <out>/4_original_nivelado/ (dinamica nivelada, pico em -9 dBFS)
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import torch

sys.path.insert(0, str(Path(__file__).parent))
import separar  # noqa: E402  (reaproveita carregar_pipeline e o ajuste do speechbrain)

SR16 = 16000
PICO_DB = -9.0


def log(m):
    print(m, flush=True)


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, args)], check=True)


def intervalos(segs, falante, pad, gap, dur):
    """Trechos do falante com margem; junta pausas curtas (< gap) para nao picotar a fala."""
    iv = sorted((max(0.0, s["inicio"] - pad), min(dur, s["fim"] + pad)) for s in segs if s["falante"] == falante)
    fundidos = []
    for a, b in iv:
        if fundidos and a - fundidos[-1][1] < gap:
            fundidos[-1][1] = max(fundidos[-1][1], b)
        else:
            fundidos.append([a, b])
    return fundidos


def mascara(iv, n, sr, fade=0.03):
    m = np.zeros(n, dtype=np.float32)
    f = int(fade * sr)
    rampa = np.linspace(0, 1, f, dtype=np.float32) if f else np.zeros(0, np.float32)
    for a, b in iv:
        ia, ib = int(a * sr), min(n, int(b * sr))
        m[ia:ib] = 1.0
        if f:
            ra = max(0, ia - f)
            m[ra:ia] = np.maximum(m[ra:ia], rampa[len(rampa) - (ia - ra):])
            rb = min(n, ib + f)
            m[ib:rb] = np.maximum(m[ib:rb], rampa[::-1][: rb - ib])
    return m


def para_mp3(wav, mp3):
    ffmpeg("-i", wav, "-c:a", "libmp3lame", "-q:a", "2", mp3)


def nivelar(wav_in, wav_out):
    ffmpeg("-i", wav_in, "-af", "dynaudnorm=f=250:g=15:p=0.9:m=10:s=5", "-c:a", "pcm_f32le", wav_out)
    y, sr = sf.read(wav_out, dtype="float32")
    y = y / (float(np.max(np.abs(y))) or 1.0) * 10 ** (PICO_DB / 20)
    sf.write(wav_out, y, sr, subtype="FLOAT")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--falantes", type=int, help="numero de pessoas")
    ap.add_argument("--pad", type=float, default=0.15, help="margem (s) antes/depois de cada trecho")
    ap.add_argument("--gap", type=float, default=0.6, help="pausas menores que isso (s) sao preenchidas")
    ap.add_argument("--nivelar", action="store_true")
    args = ap.parse_args()

    token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_TOKEN")
    if not token:
        sys.exit("Defina HF_TOKEN.")
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "_tmp_original"
    tmp.mkdir(exist_ok=True)

    log("1/3 Extraindo audio original (48 kHz) e versao 16 kHz para a IA...")
    orig = tmp / "original48k.wav"
    a16 = tmp / "audio16k.wav"
    # os canais L/R do arquivo tem fase invertida: usar so o esquerdo (mono comum cancelaria o som)
    ffmpeg("-i", args.entrada, "-vn", "-af", "pan=mono|c0=c0", "-ar", 48000, "-c:a", "pcm_f32le", orig)
    ffmpeg("-i", orig, "-ar", SR16, "-c:a", "pcm_f32le", a16)
    info = sf.info(orig)
    dur = info.frames / info.samplerate
    log(f"    {dur / 60:.1f} min, {info.samplerate} Hz")

    log("2/3 Identificando quem fala (pyannote community-1, GPU)...")
    import torchaudio

    pipe = separar.carregar_pipeline("pyannote/speaker-diarization-community-1", token)
    wav, sr = torchaudio.load(str(a16))
    kw = {"num_speakers": args.falantes} if args.falantes else {}
    saida = pipe({"waveform": wav, "sample_rate": sr}, **kw)
    ann = getattr(saida, "speaker_diarization", saida)
    segs = separar.segmentos_de(ann)
    falantes = sorted({s["falante"] for s in segs})
    (out / "falantes_original.json").write_text(json.dumps(segs, indent=1, ensure_ascii=False), encoding="utf-8")
    log(f"    {len(falantes)} falantes, {len(segs)} trechos")
    del pipe
    torch.cuda.empty_cache()

    log("3/3 Recortando o audio original por pessoa...")
    audio, sr48 = sf.read(orig, dtype="float32")
    pasta = out / "3_original_separado"
    pasta.mkdir(exist_ok=True)
    pasta_n = out / "4_original_nivelado"
    if args.nivelar:
        pasta_n.mkdir(exist_ok=True)
    escala = 10 ** (-1 / 20) / (float(np.max(np.abs(audio))) or 1.0)  # mesma escala p/ todos: mantem volume relativo
    for f in falantes:
        iv = intervalos(segs, f, args.pad, args.gap, dur)
        x = audio * mascara(iv, len(audio), sr48) * escala
        w = tmp / f"{f}.wav"
        sf.write(w, x, sr48, subtype="FLOAT")
        para_mp3(w, pasta / f"{f}.mp3")
        log(f"    {f}: {sum(b - a for a, b in iv) / 60:.1f} min de fala")
        if args.nivelar:
            n = tmp / f"{f}_n.wav"
            nivelar(w, n)
            para_mp3(n, pasta_n / f"{f}.mp3")
    import shutil

    shutil.rmtree(tmp, ignore_errors=True)
    log(f"Pronto: {out}")


if __name__ == "__main__":
    main()
