"""Transcricao precisa pt-BR com faster-whisper large-v3 (GPU via cublas do torch, fallback CPU). Gera .json (palavras), .txt (segmentos com timecode) e .srt."""
import argparse
import json
import os
import sys

os.environ.setdefault("HF_HOME", r"D:\Dev\huggingface-cache")
import torch  # noqa: E402  (carrega as DLLs CUDA do torch)

lib = os.path.join(os.path.dirname(torch.__file__), "lib")
os.add_dll_directory(lib)
os.environ["PATH"] = lib + os.pathsep + os.environ["PATH"]
from faster_whisper import WhisperModel  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("audio")
ap.add_argument("--out", required=True, help="prefixo de saida sem extensao")
ap.add_argument("--model", default="large-v3")
ap.add_argument("--lang", default="pt")
ap.add_argument("--prompt", default="Vcast, Breno Maciel, Fabrício Alva, Vanguarda Martech, Fernando Lira, marketing, vendas, gestão empresarial.")
a = ap.parse_args()


def hms(t, ms=False):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    if ms:
        return "%02d:%02d:%02d,%03d" % (h, m, int(s), int((s - int(s)) * 1000))
    return "%02d:%02d:%02d" % (h, m, int(s))


try:
    model = WhisperModel(a.model, device="cuda", compute_type="int8_float16")
    dev = "cuda"
except Exception as e:
    print("GPU indisponivel:", e, file=sys.stderr)
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    dev = "cpu"
print("device", dev, flush=True)
segs, info = model.transcribe(a.audio, language=a.lang, beam_size=5, vad_filter=True, word_timestamps=True,
                              initial_prompt=a.prompt, condition_on_previous_text=False)
out = []
txt = open(a.out + ".txt", "w", encoding="utf-8")
srt = open(a.out + ".srt", "w", encoding="utf-8")
for i, s in enumerate(segs, 1):
    out.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                "words": [{"w": w.word, "s": w.start, "e": w.end, "p": round(w.probability, 2)} for w in (s.words or [])]})
    txt.write("[%s] %s\n" % (hms(int(s.start)), s.text.strip()))
    srt.write("%d\n%s --> %s\n%s\n\n" % (i, hms(s.start, True), hms(s.end, True), s.text.strip()))
    if i % 50 == 0:
        txt.flush()
        srt.flush()
        print("seg", i, hms(int(s.end)), flush=True)
txt.close()
srt.close()
json.dump(out, open(a.out + ".json", "w", encoding="utf-8"), ensure_ascii=False)
print("done", len(out), "duration", info.duration)
