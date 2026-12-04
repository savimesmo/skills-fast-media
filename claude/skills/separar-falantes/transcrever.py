"""Transcreve um video/audio com faster-whisper na GPU (sem fallback para CPU).

Usa so o canal esquerdo: nos exports do Premiere deste projeto L/R tem fase invertida e o
mono comum cancela a voz.

Saidas em <out>/: transcricao.txt ([hh:mm:ss] texto), transcricao.srt, palavras.json
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path


def ts(x, srt=False):
    h, r = divmod(x, 3600)
    m, s = divmod(r, 60)
    if srt:
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--modelo", default="large-v3")
    ap.add_argument("--idioma", default="pt")
    args = ap.parse_args()

    import torch

    if not torch.cuda.is_available():
        sys.exit("GPU indisponivel: abortando (nao roda em CPU).")

    args.out.mkdir(parents=True, exist_ok=True)
    wav = args.out / "_audio16k.wav"
    print("1/2 Extraindo audio (canal esquerdo)...", flush=True)
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(args.entrada), "-vn", "-af", "pan=mono|c0=c0",
         "-ar", "16000", "-c:a", "pcm_s16le", str(wav)],
        check=True,
    )

    from faster_whisper import WhisperModel

    print(f"2/2 Transcrevendo com {args.modelo} na GPU...", flush=True)
    wm = WhisperModel(args.modelo, device="cuda", compute_type="int8_float16")
    t0 = time.time()
    it, info = wm.transcribe(
        str(wav), language=args.idioma, word_timestamps=True, vad_filter=True,
        beam_size=5, condition_on_previous_text=False,
    )
    total = info.duration
    linhas, srt, palavras = [], [], []
    for i, seg in enumerate(it, 1):
        txt = seg.text.strip()
        linhas.append(f"[{ts(seg.start)}] {txt}")
        srt.append(f"{i}\n{ts(seg.start, True)} --> {ts(seg.end, True)}\n{txt}\n")
        palavras += [{"inicio": w.start, "fim": w.end, "texto": w.word, "prob": round(w.probability, 3)} for w in seg.words or []]
        if i % 20 == 0:
            print(f"    {seg.end / 60:.1f} / {total / 60:.1f} min ({time.time() - t0:.0f}s)", flush=True)
    (args.out / "transcricao.txt").write_text("\n".join(linhas), encoding="utf-8")
    (args.out / "transcricao.srt").write_text("\n".join(srt), encoding="utf-8")
    (args.out / "palavras.json").write_text(json.dumps(palavras, ensure_ascii=False), encoding="utf-8")
    wav.unlink(missing_ok=True)
    print(f"Pronto: {len(linhas)} trechos, {len(palavras)} palavras em {time.time() - t0:.0f}s -> {args.out}", flush=True)


if __name__ == "__main__":
    main()
