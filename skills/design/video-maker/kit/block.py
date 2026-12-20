"""Render one block of the club's motion library on a plain background, without changing the library.

    python3 block.py D1 out_folder [background.mp4]     codes are in motion/library/index.html
"""
import subprocess, sys, tempfile
from pathlib import Path

MOTION = Path.home() / "University/CyberClub/video_pipeline/motion"
sys.path.insert(0, str(MOTION))
import visuals_float as v

whole = v.overlay


def only_the_credit(spec, size):
    """Keep the source or "Recreation" line. Drop the caption, which YouTube shows, and the library's own label."""
    rgb, alpha = whole({**spec, "caption": None}, size)
    alpha[:120] = 0
    return rgb, alpha


v.overlay = only_the_credit
code, out = sys.argv[1], Path(sys.argv[2]).resolve()
with tempfile.TemporaryDirectory() as tmp:
    background = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else Path(tmp) / "plain.mp4"
    if len(sys.argv) < 4:   # the library darkens its background to 46%, so this grey ends up near black
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=#3a3d42:s=270x480:r=30:d=8", background], check=True)
    v.VIDEO, v.OUT, v.REVIEW = background, out, out
    sys.argv = ["visuals_float.py", "--only", code, "--jobs", "1"]
    v.main()
