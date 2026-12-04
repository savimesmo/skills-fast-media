import argparse
import os
import subprocess

FONT = "C\:/Windows/Fonts/arial.ttf"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, required=True)
    ap.add_argument("--fps", type=float, default=2.0, help="frames por segundo")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--rows", type=int, default=3)
    ap.add_argument("--width", type=int, default=480)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    vf = (
        "fps=%s,scale=%d:-2,"
        "drawtext=fontfile='%s':text='%%{pts\:hms\:%s}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,"
        "tile=%dx%d:padding=4:margin=4"
    ) % (a.fps, a.width, FONT, a.start, a.cols, a.rows)
    cmd = ["ffmpeg", "-y", "-ss", str(a.start), "-t", str(a.end - a.start), "-i", a.video, "-vf", vf,
           "-q:v", "3", os.path.join(a.out, "sheet_%03d.jpg")]
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, errors="replace")
    if r.returncode != 0:
        print(r.stderr[-1500:])
    print(sorted(os.listdir(a.out)))


if __name__ == "__main__":
    main()
