"""Recover a full-canvas RGBA plate from matching black/white screen renders."""
import argparse
from pathlib import Path

from PIL import Image, ImageChops


def bake(black, white):
    if black.size != white.size:
        raise ValueError("The two captures must have identical dimensions")
    black, white = black.convert("RGB"), white.convert("RGB")
    if any(v % 2 for v in black.size):
        raise ValueError("Use an even-sized delivery canvas for 4:2:0 video")
    delta = ImageChops.subtract(white, black)
    r, g, b = delta.split()
    if max(ImageChops.difference(r, c).getextrema()[1] for c in (g, b)) > 3:
        raise ValueError("The exposures differ in color; lock the camera and lighting")
    if ImageChops.subtract(black, white).getextrema() != ((0, 0),) * 3:
        raise ValueError("Capture the identical scene with the display black, then white")
    alpha = ImageChops.invert(delta.convert("L"))
    if alpha.getextrema()[0] > 6 or alpha.getextrema()[1] != 255:
        raise ValueError("Expected both an open display and opaque artwork")
    # Black exposure contains premultiplied foreground. Pillow's RGBa -> RGBA
    # conversion removes that premultiplication before storing a straight-alpha PNG.
    return Image.merge("RGBa", (*black.split(), alpha)).convert("RGBA")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("black", type=Path)
    cli.add_argument("white", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    with Image.open(args.black) as dark, Image.open(args.white) as light:
        plate = bake(dark, light)
    with args.output.open("xb") as stream:
        plate.save(stream, "PNG")


if __name__ == "__main__":
    main()
