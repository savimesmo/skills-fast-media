"""Varre o video inteiro em baixa resolucao e lista eventos: texto amarelo, flash branco, preto, card branco, cortes."""
import argparse
import json
import subprocess
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("video")
ap.add_argument("--out", required=True)
ap.add_argument("--fps", type=float, default=4.0)
ap.add_argument("--start", type=float, default=0.0)
ap.add_argument("--end", type=float, default=None)
a = ap.parse_args()
W, H = 160, 90
cmd = ["ffmpeg", "-loglevel", "error", "-ss", str(a.start)]
if a.end:
    cmd += ["-t", str(a.end - a.start)]
cmd += ["-i", a.video, "-vf", "fps=%s,scale=%d:%d" % (a.fps, W, H), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
size = W * H * 3
rows = []
prev = None
i = 0
while True:
    buf = p.stdout.read(size)
    if len(buf) < size:
        break
    f = np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 3).astype(np.int16)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    lum = (r + g + b) / 3.0
    yellow = float(((r > 225) & (g > 205) & (b < 90)).mean())
    white = float(((r > 235) & (g > 235) & (b > 235)).mean())
    diff = float(np.abs(f - prev).mean()) if prev is not None else 0.0
    rows.append([round(a.start + i / a.fps, 2), round(float(lum.mean()), 1), round(yellow, 4), round(white, 4), round(diff, 1)])
    prev = f
    i += 1
json.dump(rows, open(a.out, "w"))
print("frames", len(rows))
