"""Transcricao avancada na GPU: faster-whisper (palavra a palavra) + pyannote (quem fala).

Usa so o canal esquerdo (nos exports deste projeto L/R tem fase invertida; mono comum cancela a voz).
Nao roda em CPU.

Saidas em <out>/:
  transcricao_por_falante.md   [hh:mm:ss] SPEAKER_xx: texto   ([?] = palavras de baixa confianca)
  transcricao_por_falante.txt  mesma coisa, texto puro com tempos em segundos
  palavras.json                cada palavra: inicio, fim, probabilidade, falante, sobreposta
  relatorio.txt                qualidade (confianca media, % duvidosa, minutos por pessoa)
"""
import argparse
import gc
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).parent))


def ts(x):
    h, r = divmod(x, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}"


def log(m):
    print(m, flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--modelo", default="large-v3")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--falantes", type=int, help="numero exato de pessoas, se souber")
    ap.add_argument("--max-falantes", type=int, default=3)
    args = ap.parse_args()

    import torch

    if not torch.cuda.is_available():
        sys.exit("GPU indisponivel: abortando (nao roda em CPU).")
    token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_TOKEN")
    if not token:
        sys.exit("Defina HF_TOKEN.")

    args.out.mkdir(parents=True, exist_ok=True)
    wav = args.out / "_audio16k.wav"
    log("1/4 Extraindo audio (canal esquerdo)...")
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(args.entrada), "-vn", "-af", "pan=mono|c0=c0",
         "-ar", "16000", "-c:a", "pcm_s16le", str(wav)],
        check=True,
    )
    audio, sr = sf.read(wav, dtype="float32")

    from faster_whisper import WhisperModel

    log(f"2/4 Transcrevendo ({args.modelo}, GPU), palavra a palavra...")
    wm = WhisperModel(args.modelo, device="cuda", compute_type="int8_float16")
    t0 = time.time()
    it, info = wm.transcribe(
        audio, language=args.idioma, word_timestamps=True, vad_filter=True,
        beam_size=5, condition_on_previous_text=False,
    )
    palavras = []
    for i, seg in enumerate(it, 1):
        for w in seg.words or []:
            palavras.append({"inicio": float(w.start), "fim": float(w.end), "texto": w.word, "prob": round(float(w.probability), 3)})
        if i % 20 == 0:
            log(f"    {seg.end / 60:.1f} / {info.duration / 60:.1f} min ({time.time() - t0:.0f}s)")
    log(f"    {len(palavras)} palavras em {time.time() - t0:.0f}s")
    del wm
    gc.collect()
    torch.cuda.empty_cache()

    log("3/4 Identificando quem fala (pyannote community-1, GPU)...")
    import torchaudio
    import separar

    pipe = separar.carregar_pipeline("pyannote/speaker-diarization-community-1", token)
    wave, sr_ = torchaudio.load(str(wav))
    kw = {"num_speakers": args.falantes} if args.falantes else {"min_speakers": 1, "max_speakers": args.max_falantes}
    saida = pipe({"waveform": wave, "sample_rate": sr_}, **kw)
    ann = getattr(saida, "speaker_diarization", saida)
    segs = separar.segmentos_de(ann)
    log(f"    {len({s['falante'] for s in segs})} falantes, {len(segs)} trechos")

    log("4/4 Juntando texto e falantes...")
    for p in palavras:
        meio = (p["inicio"] + p["fim"]) / 2
        cand = [s for s in segs if s["inicio"] - 0.2 <= meio <= s["fim"] + 0.2]
        if cand:
            # prefere quem esta falando exatamente no meio da palavra; senao o mais proximo
            cand.sort(key=lambda s: (not (s["inicio"] <= meio <= s["fim"]), abs((s["inicio"] + s["fim"]) / 2 - meio)))
            p["falante"] = cand[0]["falante"]
            p["sobreposta"] = len({s["falante"] for s in cand if s["inicio"] <= meio <= s["fim"]}) > 1
        else:
            prox = min(segs, key=lambda s: min(abs(s["inicio"] - meio), abs(s["fim"] - meio)))
            p["falante"], p["sobreposta"] = prox["falante"], False

    turnos = []
    for p in palavras:
        t = turnos[-1] if turnos else None
        if t and t["falante"] == p["falante"] and p["inicio"] - t["fim"] < 1.5:
            t["palavras"].append(p)
            t["fim"] = p["fim"]
        else:
            turnos.append({"falante": p["falante"], "inicio": p["inicio"], "fim": p["fim"], "palavras": [p]})

    def texto(t, marcar):
        out = []
        for w in t["palavras"]:
            out.append(w["texto"] + (" [?]" if marcar and w["prob"] < 0.5 else ""))
        return "".join(out).strip()

    md = [f"# Transcricao avancada - {args.entrada.name}\n", "`[?]` = palavra de baixa confianca; *(sobreposto)* = mais de uma pessoa falando.\n"]
    txt = []
    for t in turnos:
        sob = " *(sobreposto)*" if any(w["sobreposta"] for w in t["palavras"]) else ""
        md.append(f"**[{ts(t['inicio'])}] {t['falante']}**{sob}: {texto(t, True)}\n")
        txt.append(f"[{t['inicio']:.1f}-{t['fim']:.1f}] {t['falante']}: {texto(t, False)}")
    (args.out / "transcricao_por_falante.md").write_text("\n".join(md), encoding="utf-8")
    (args.out / "transcricao_por_falante.txt").write_text("\n".join(txt), encoding="utf-8")
    (args.out / "palavras.json").write_text(json.dumps(palavras, ensure_ascii=False), encoding="utf-8")

    probs = np.array([p["prob"] for p in palavras]) if palavras else np.zeros(1)
    por = {}
    for p in palavras:
        por.setdefault(p["falante"], []).append(p)
    rel = [
        f"duracao do audio: {info.duration / 60:.1f} min",
        f"palavras: {len(palavras)} (~{len(palavras) / (info.duration / 60):.0f}/min)",
        f"confianca media: {probs.mean():.2f} | palavras duvidosas (<0.5): {100 * (probs < 0.5).mean():.1f}%",
    ] + [f"{f}: {len(v)} palavras, {sum(w['fim'] - w['inicio'] for w in v) / 60:.1f} min falados" for f, v in sorted(por.items())]
    (args.out / "relatorio.txt").write_text("\n".join(rel), encoding="utf-8")
    wav.unlink(missing_ok=True)
    log("\n".join(rel))
    log(f"Pronto: {args.out}")


if __name__ == "__main__":
    main()
