"""Encode one SOLIDWORKS Capture sequence, then count decoded frames."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("frames", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--fps", type=int, default=25, choices=range(1, 121), metavar="1..120")
    p.add_argument("--ffmpeg", default="ffmpeg")
    args = p.parse_args()
    target = args.output.resolve()
    if target.suffix.lower() != ".mp4" or target.exists():
        p.error("Choose a new .mp4 output path")
    frames = sorted(args.frames.glob("*.bmp"))
    if not frames or any(f.name != f"{i:06d}.bmp" for i, f in enumerate(frames)):
        p.error("Expected consecutive BMPs starting at 000000.bmp")
    target.parent.mkdir(parents=True, exist_ok=True)
    cmd = [args.ffmpeg, "-nostdin", "-v", "error", "-xerror"]
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        movie = Path(temp) / "take.mp4"
        subprocess.run(cmd + [
            "-framerate", str(args.fps), "-start_number", "0",
            "-i", str(args.frames / "%06d.bmp"), "-frames:v", str(len(frames)),
            "-c:v", "libx264", "-crf", "14", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", str(movie)
        ], check=True)
        result = subprocess.run(cmd + [
            "-i", str(movie), "-map", "0:v:0", "-progress", "pipe:1",
            "-f", "null", "-"
        ], check=True, capture_output=True, text=True)
        counts = re.findall(r"^frame=\s*(\d+)", result.stdout, re.M)
        if not counts or int(counts[-1]) != len(frames):
            raise RuntimeError("Decoded frame count differs from the source")
        if target.exists():
            raise FileExistsError(target)
        movie.rename(target)
    print(f"{target} | {len(frames)} frames | {len(frames)/args.fps:.2f} s")


if __name__ == "__main__":
    main()
