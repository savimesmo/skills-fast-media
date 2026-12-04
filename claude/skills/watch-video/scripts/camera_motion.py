"""Detecta movimentos de camera (zoom/push-in/pan) dentro de cada plano. Saida: json com planos e deriva acumulada."""
import argparse
import json
import subprocess
import cv2
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("video")
ap.add_argument("--out", required=True)
ap.add_argument("--fps", type=float, default=5.0)
ap.add_argument("--start", type=float, default=0.0)
ap.add_argument("--end", type=float, default=None)
a = ap.parse_args()
W, H = 320, 180
cmd = ["ffmpeg", "-loglevel", "error", "-ss", str(a.start)]
if a.end:
    cmd += ["-t", str(a.end - a.start)]
cmd += ["-i", a.video, "-vf", "fps=%s,scale=%d:%d,format=gray" % (a.fps, W, H), "-f", "rawvideo", "-"]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
orb = cv2.ORB_create(400)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
prev = None
pk = pd = None
shots = []
cur = None
i = 0
while True:
    buf = p.stdout.read(W * H)
    if len(buf) < W * H:
        break
    g = np.frombuffer(buf, dtype=np.uint8).reshape(H, W)
    t = a.start + i / a.fps
    i += 1
    kp, des = orb.detectAndCompute(g, None)
    cut = True
    sc = tx = ty = 0.0
    if prev is not None and des is not None and pd is not None and len(kp) > 12 and len(pk) > 12:
        m = bf.match(pd, des)
        m = sorted(m, key=lambda x: x.distance)[:150]
        if len(m) >= 12:
            src = np.float32([pk[x.queryIdx].pt for x in m])
            dst = np.float32([kp[x.trainIdx].pt for x in m])
            M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=2.0)
            if M is not None and inl is not None and inl.sum() >= 10 and float(inl.sum()) / len(m) > 0.4:
                s = float(np.hypot(M[0, 0], M[1, 0]))
                if 0.9 < s < 1.1:
                    cut = False
                    sc = float(np.log(s))
                    tx, ty = float(M[0, 2]) / W, float(M[1, 2]) / H
    if cut:
        if cur:
            shots.append(cur)
        cur = {"start": round(t, 2), "end": round(t, 2), "zoom": 0.0, "px": 0.0, "py": 0.0, "n": 1}
    else:
        cur["end"] = round(t, 2)
        cur["zoom"] += sc
        cur["px"] += tx
        cur["py"] += ty
        cur["n"] += 1
    prev, pk, pd = g, kp, des
if cur:
    shots.append(cur)
for s in shots:
    s["zoom_pct"] = round((np.exp(s["zoom"]) - 1) * 100, 1)
    s["pan_x_pct"] = round(s["px"] * 100, 1)
    s["pan_y_pct"] = round(s["py"] * 100, 1)
    del s["zoom"], s["px"], s["py"]
json.dump(shots, open(a.out, "w"))
print("shots", len(shots))
