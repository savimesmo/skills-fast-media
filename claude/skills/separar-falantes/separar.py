"""Separa os falantes de um video/audio de podcast (com crosstalk), 100% local.

Saidas em <out>/:
  falantes.rttm / falantes.json   quem fala quando (sobreposicao preservada)
  SPEAKER_xx.wav                  uma faixa por pessoa (com --separar: fala sobreposta separada por IA)
  transcricao.md / transcricao.srt  texto por pessoa, com marca [sobreposto]
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import torch

SR = 16000
os.environ.setdefault("HF_HOME", r"D:\Vibecodas\separar-falantes\hf_cache")  # modelos no D:, nao no C:


PICO_DB = -9.0  # teto de pico das faixas niveladas


def para_mp3(wav: Path, mp3: Path):
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-c:a", "libmp3lame", "-q:a", "2", str(mp3)],
        check=True,
    )


def log(msg):
    print(msg, flush=True)


def extrair_audio(entrada: Path, destino: Path):
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(entrada), "-vn", "-af", "pan=mono|c0=c0", "-ar", str(SR), str(destino)],
        check=True,
    )


def ajustar_speechbrain():
    """pyannote 4.0.x chama o speechbrain com parametros do formato antigo (token, revision,
    huggingface_cache_dir); o speechbrain 1.1 nao aceita e quebra. O modelo de voz e publico."""
    try:
        from speechbrain.inference import EncoderClassifier
    except Exception:
        return
    original = EncoderClassifier.from_hparams.__func__

    def from_hparams(cls, *a, **kw):
        for k in ("token", "huggingface_cache_dir", "revision"):
            kw.pop(k, None)
        opts = dict(kw.get("run_opts") or {})
        if "device" in opts:
            opts["device"] = str(opts["device"])  # speechbrain 1.1 espera texto, nao torch.device
            kw["run_opts"] = opts
        return original(cls, *a, **kw)

    EncoderClassifier.from_hparams = classmethod(from_hparams)


def carregar_pipeline(nome, token):
    from pyannote.audio import Pipeline

    ajustar_speechbrain()

    pipe = Pipeline.from_pretrained(nome, token=token)
    if pipe is None:
        sys.exit(
            f"Nao consegui baixar '{nome}'. Aceite os termos em https://hf.co/{nome} "
            "(logado na sua conta) e confira o HF_TOKEN."
        )
    return pipe.to(torch.device("cuda" if torch.cuda.is_available() else "cpu"))


def diarizar(wav_path, token, n_falantes, separar):
    """Retorna (annotation, fontes) onde fontes = array (amostras, falantes) ou None."""
    import torchaudio

    wav, sr = torchaudio.load(str(wav_path))
    entrada = {"waveform": wav, "sample_rate": sr}
    kw = {"num_speakers": n_falantes} if n_falantes else {}

    if separar:
        pipe = carregar_pipeline("pyannote/speech-separation-ami-1.0", token)
        saida = pipe(entrada, **kw)
        if isinstance(saida, tuple):
            ann, fontes = saida
        else:  # pyannote 4.x
            ann = getattr(saida, "speaker_diarization", saida[0])
            fontes = getattr(saida, "sources", saida[1])
        fontes = np.asarray(getattr(fontes, "data", fontes))
        return ann, fontes

    for nome in ("pyannote/speaker-diarization-community-1", "pyannote/speaker-diarization-3.1"):
        try:
            pipe = carregar_pipeline(nome, token)
            break
        except SystemExit:
            if nome.endswith("3.1"):
                raise
    saida = pipe(entrada, **kw)
    ann = getattr(saida, "speaker_diarization", saida)
    return ann, None


def segmentos_de(ann):
    segs = [
        {"inicio": float(t.start), "fim": float(t.end), "falante": spk}
        for t, _, spk in ann.itertracks(yield_label=True)
    ]
    return sorted(segs, key=lambda s: s["inicio"])


def faixas_mascaradas(audio, segs, falantes, margem=0.05):
    """Fallback sem separacao por IA: cada faixa mantem so os trechos do falante (crosstalk fica nas duas)."""
    faixas = {}
    for f in falantes:
        m = np.zeros(len(audio), dtype=np.float32)
        for s in segs:
            if s["falante"] == f:
                a = max(0, int((s["inicio"] - margem) * SR))
                b = min(len(audio), int((s["fim"] + margem) * SR))
                m[a:b] = 1.0
        faixas[f] = audio * m
    return faixas


def transcrever(audio, modelo, idioma, device):
    from faster_whisper import WhisperModel

    wm = WhisperModel(modelo, device=device, compute_type="int8_float16" if device == "cuda" else "int8")
    it, _ = wm.transcribe(
        audio.astype(np.float32), language=idioma, word_timestamps=True, vad_filter=True, beam_size=5
    )
    palavras = []
    for seg in it:
        for w in seg.words or []:
            palavras.append({"inicio": w.start, "fim": w.end, "texto": w.word})
    return palavras


def sobreposto(t, segs_outros):
    return any(s["inicio"] <= t <= s["fim"] for s in segs_outros)


def montar_turnos(palavras_por_falante, segs):
    """Junta palavras de todos os falantes em ordem de tempo e agrupa em turnos."""
    todas = [
        {**p, "falante": f} for f, ps in palavras_por_falante.items() for p in ps
    ]
    todas.sort(key=lambda p: p["inicio"])
    turnos = []
    for p in todas:
        meio = (p["inicio"] + p["fim"]) / 2
        outros = [s for s in segs if s["falante"] != p["falante"]]
        p["sobreposto"] = sobreposto(meio, outros)
        t = turnos[-1] if turnos else None
        if t and t["falante"] == p["falante"] and p["inicio"] - t["fim"] < 1.2:
            t["texto"] += p["texto"]
            t["fim"] = p["fim"]
            t["sobreposto"] = t["sobreposto"] or p["sobreposto"]
        else:
            turnos.append(
                {"falante": p["falante"], "inicio": p["inicio"], "fim": p["fim"], "texto": p["texto"], "sobreposto": p["sobreposto"]}
            )
    return turnos


def nivelar(f, x, segs_f, pasta_niv):
    """2_nivelado: silencia onde a pessoa nao fala, nivela a dinamica e fixa o pico em PICO_DB."""
    pasta_niv.mkdir(exist_ok=True)
    mascarado = faixas_mascaradas(x, segs_f, [f], margem=0.15)[f]
    tmp = pasta_niv / f"_{f}.wav"
    sf.write(tmp, mascarado, SR, subtype="FLOAT")
    niv = pasta_niv / f"{f}_nivelado.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-af", "dynaudnorm=f=250:g=15:p=0.9:m=10:s=5",
         "-c:a", "pcm_f32le", str(niv)],
        check=True,
    )
    y, _ = sf.read(niv, dtype="float32")
    y = y / (float(np.max(np.abs(y))) or 1.0) * 10 ** (PICO_DB / 20)  # pico exatamente em PICO_DB
    sf.write(niv, y, SR, subtype="FLOAT")
    para_mp3(niv, pasta_niv / f"{f}.mp3")
    tmp.unlink()
    niv.unlink()


def ts(seg, srt=False):
    h, r = divmod(seg, 3600)
    m, s = divmod(r, 60)
    if srt:
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada", type=Path, help="video ou audio")
    ap.add_argument("--out", type=Path, help="pasta de saida (padrao: <arquivo>_falantes)")
    ap.add_argument("--falantes", type=int, help="numero de pessoas, se souber (melhora muito)")
    ap.add_argument("--separar", action="store_true", help="separa a fala sobreposta em faixas por IA (mais lento)")
    ap.add_argument("--sem-transcricao", action="store_true")
    ap.add_argument("--sem-nivelar", action="store_true", help="so separa; nivela depois com --so-nivelar")
    ap.add_argument("--so-nivelar", action="store_true", help="nivela as faixas ja separadas em --out")
    ap.add_argument("--modelo", default="large-v3", help="modelo whisper (small, medium, large-v3)")
    ap.add_argument("--idioma", default="pt")
    args = ap.parse_args()

    token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_TOKEN")
    if not token:
        sys.exit("Defina HF_TOKEN (token do Hugging Face).")

    out = args.out or args.entrada.with_name(args.entrada.stem + "_falantes")
    out.mkdir(parents=True, exist_ok=True)
    device = "cuda" if torch.cuda.is_available() else "cpu"

    if args.so_nivelar:
        segs = json.loads((out / "falantes.json").read_text(encoding="utf-8"))
        log("Nivelando as faixas ja separadas...")
        for wav in sorted((out / "_float").glob("*.wav")):
            x, _ = sf.read(wav, dtype="float32")
            nivelar(wav.stem, x, [s for s in segs if s["falante"] == wav.stem], out / "2_nivelado")
        shutil.rmtree(out / "_float", ignore_errors=True)
        log(f"Pronto: {out}")
        return

    log("1/4 Extraindo audio...")
    wav_path = out / "_audio16k.wav"
    extrair_audio(args.entrada, wav_path)
    audio, _ = sf.read(wav_path, dtype="float32")

    log("2/4 Identificando quem fala quando (inclui sobreposicao)...")
    ann, fontes = diarizar(wav_path, token, args.falantes, args.separar)
    segs = segmentos_de(ann)
    falantes = sorted({s["falante"] for s in segs})
    (out / "falantes.rttm").write_text(
        "".join(
            f"SPEAKER {args.entrada.stem} 1 {s['inicio']:.3f} {s['fim'] - s['inicio']:.3f} <NA> <NA> {s['falante']} <NA> <NA>\n"
            for s in segs
        ),
        encoding="utf-8",
    )
    (out / "falantes.json").write_text(json.dumps(segs, indent=1, ensure_ascii=False), encoding="utf-8")
    log(f"    {len(falantes)} falantes, {len(segs)} trechos")

    log("3/4 Gerando uma faixa por pessoa...")
    if fontes is not None:
        faixas = {}
        for i, f in enumerate(falantes[: fontes.shape[1]]):
            x = fontes[:, i]
            faixas[f] = x[: len(audio)]
    else:
        faixas = faixas_mascaradas(audio, segs, falantes)
    pasta_sep = out / "1_separado"
    pasta_float = out / "_float"  # copia sem perda, usada depois pelo --so-nivelar
    pasta_sep.mkdir(exist_ok=True)
    pasta_float.mkdir(exist_ok=True)
    for f, x in faixas.items():
        # 1_separado: so a separacao, sem mexer no volume
        # as fontes da IA nao tem escala fixa e podem passar de 1.0 (estoura ao gravar): pico em -1 dBFS
        x = x / (float(np.max(np.abs(x))) or 1.0) * 10 ** (-1 / 20)
        sf.write(pasta_float / f"{f}.wav", x, SR, subtype="FLOAT")
        para_mp3(pasta_float / f"{f}.wav", pasta_sep / f"{f}.mp3")
        if not args.sem_nivelar:
            nivelar(f, x, [s for s in segs if s["falante"] == f], out / "2_nivelado")
    if not args.sem_nivelar:
        shutil.rmtree(pasta_float, ignore_errors=True)
    else:
        log("Separacao concluida. Nivelamento NAO feito (rode com --so-nivelar apos conferir).")

    if args.sem_transcricao:
        log(f"Pronto: {out}")
        return

    log("4/4 Transcrevendo por pessoa...")
    palavras = {f: transcrever(x, args.modelo, args.idioma, device) for f, x in faixas.items()}
    turnos = montar_turnos(palavras, segs)

    md = [f"# Transcricao por falante - {args.entrada.name}\n"]
    srt = []
    for i, t in enumerate(turnos, 1):
        marca = " *[sobreposto]*" if t["sobreposto"] else ""
        md.append(f"**[{ts(t['inicio'])}] {t['falante']}**{marca}: {t['texto'].strip()}\n")
        srt.append(f"{i}\n{ts(t['inicio'], True)} --> {ts(t['fim'], True)}\n{t['falante']}: {t['texto'].strip()}\n")
    (out / "transcricao.md").write_text("\n".join(md), encoding="utf-8")
    (out / "transcricao.srt").write_text("\n".join(srt), encoding="utf-8")
    wav_path.unlink(missing_ok=True)
    log(f"Pronto: {out}")


if __name__ == "__main__":
    main()
