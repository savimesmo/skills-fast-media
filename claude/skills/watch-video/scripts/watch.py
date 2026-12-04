import argparse
import json
import os
import re
import subprocess
import sys
from typing import List, Optional


def run(cmd: List[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")


def fmt(t: float) -> str:
    t = int(t)
    return "%02d:%02d:%02d" % (t // 3600, (t % 3600) // 60, t % 60)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--out", default=r"D:\Temp\watch-video")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--frames", type=int, default=24)
    ap.add_argument("--scene", action="store_true")
    ap.add_argument("--model", default="small")
    ap.add_argument("--lang", default=None)
    ap.add_argument("--no-transcript", action="store_true")
    a = ap.parse_args()

    src = a.source
    if re.match(r"^https?://", src):
        m = re.search(r"(?:v=|youtu\.be/)([\w-]{6,})", src)
        vid = m.group(1) if m else re.sub(r"\W+", "_", src)[-24:]
    else:
        vid = re.sub(r"\W+", "_", os.path.splitext(os.path.basename(src))[0])[:40]
    work = os.path.join(a.out, vid)
    os.makedirs(os.path.join(work, "frames"), exist_ok=True)

    video = os.path.join(work, "video.mp4")
    if re.match(r"^https?://", src):
        if not os.path.exists(video):
            r = run([sys.executable, "-m", "yt_dlp", "-f", "bv*[height<=720]+ba/b[height<=720]/b", "--merge-output-format", "mp4",
                     "--no-playlist", "-o", os.path.join(work, "video.%(ext)s"), src])
            if r.returncode != 0 or not os.path.exists(video):
                print(r.stderr[-2000:])
                sys.exit("download falhou")
    else:
        video = src

    p = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", video])
    duration = float(p.stdout.strip())
    end = min(a.end if a.end else duration, duration)
    span = max(end - a.start, 1.0)

    audio = os.path.join(work, "audio.wav")
    run(["ffmpeg", "-y", "-ss", str(a.start), "-t", str(span), "-i", video, "-vn", "-ac", "1", "-ar", "16000", audio])

    fdir = os.path.join(work, "frames")
    for f in os.listdir(fdir):
        os.remove(os.path.join(fdir, f))
    if a.scene:
        run(["ffmpeg", "-y", "-ss", str(a.start), "-t", str(span), "-i", video, "-vf",
             "select='gt(scene,0.3)',scale=640:-2,showinfo", "-vsync", "vfr", os.path.join(fdir, "tmp_%04d.jpg")])
        names = sorted(os.listdir(fdir))[: a.frames]
        for i, n in enumerate(names):
            os.rename(os.path.join(fdir, n), os.path.join(fdir, "f%03d.jpg" % i))
    else:
        step = span / a.frames
        for i in range(a.frames):
            t = a.start + step * i + step / 2
            run(["ffmpeg", "-y", "-ss", "%.2f" % t, "-i", video, "-frames:v", "1", "-vf", "scale=640:-2",
                 os.path.join(fdir, "t%06d.jpg" % int(t))])

    tpath = os.path.join(work, "transcript.txt")
    if not a.no_transcript:
        from faster_whisper import WhisperModel
        try:
            model = WhisperModel(a.model, device="cuda", compute_type="float16")
            segs, info = model.transcribe(audio, language=a.lang, vad_filter=True)
            segs = list(segs)
        except Exception:
            model = WhisperModel(a.model, device="cpu", compute_type="int8")
            segs, info = model.transcribe(audio, language=a.lang, vad_filter=True)
            segs = list(segs)
        with open(tpath, "w", encoding="utf-8") as fh:
            for s in segs:
                fh.write("[%s] %s\n" % (fmt(a.start + s.start), s.text.strip()))
    with open(os.path.join(work, "info.json"), "w", encoding="utf-8") as fh:
        json.dump({"source": src, "duration": duration, "start": a.start, "end": end}, fh)
    print("OUT", work)
    print("DURATION", fmt(duration))
    print("FRAMES", len(os.listdir(fdir)))


if __name__ == "__main__":
    main()
