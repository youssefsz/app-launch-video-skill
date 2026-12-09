"""Composite one real screen recording through a baked device plate."""
import argparse
from fractions import Fraction
from pathlib import Path
import subprocess

from PIL import Image, ImageChops


def compose(clip, plate_path, output, fps):
    rate = Fraction(fps)
    if not 0 < rate <= 240:
        raise ValueError("Specify a positive editorial frame rate up to 240 fps")
    with Image.open(plate_path) as plate:
        if plate.mode != "RGBA":
            raise ValueError("Expected an RGBA plate with a transparent display")
        w, h = plate.size
        # Ignore one-code rounding noise at the fringe of antialiased edges.
        transmission = ImageChops.invert(plate.getchannel("A"))
        box = transmission.point(lambda x: 255 if x > 3 else 0).getbbox()
        if not box or w % 2 or h % 2:
            raise ValueError("Expected a visible display and even canvas dimensions")
    x, y, right, bottom = box
    sw, sh = right - x, bottom - y
    # Compose in full-resolution RGB. Chroma subsampling before overlay would
    # round odd screen coordinates to even and shift the glass from its bezel.
    graph = (
        f"[0:v]fps={rate},scale={sw}:{sh}:force_original_aspect_ratio=decrease:"
        f"flags=lanczos,format=rgb24,pad={sw}:{sh}:(ow-iw)/2:(oh-ih)/2,"
        f"setsar=1,pad={w}:{h}:{x}:{y}[screen];"
        "[screen][1:v]overlay=0:0:format=rgb,scale=out_color_matrix=bt709:"
        "out_range=tv,format=yuv420p[video]"
    )
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-n",
        "-i", str(clip), "-i", str(plate_path), "-filter_complex_threads", "2",
        "-filter_complex", graph, "-map", "[video]", "-map", "0:a:0?",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-c:a", "aac",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-color_range", "tv", "-movflags", "+faststart", str(output)
    ], check=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("clip", type=Path)
    cli.add_argument("plate", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--fps", default="60", help="Match the edit, e.g. 30 or 60000/1001")
    args = cli.parse_args()
    compose(args.clip, args.plate, args.output, args.fps)
