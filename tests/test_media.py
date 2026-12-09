import io
from fractions import Fraction
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/app-launch-video/scripts"))
from bake_plate import bake
from check_video import check_ticks, verify
from compose import compose


def exposures(size):
    black = Image.new("RGB", size, (28, 24, 36))
    white = black.copy()
    # Odd coordinates expose any pre-overlay 4:2:0 rounding. An opaque
    # side switch and camera island must retain their spatial relationship.
    for im, fill in ((black, (0, 0, 0)), (white, (255, 255, 255))):
        draw = ImageDraw.Draw(im)
        draw.rounded_rectangle((17, 19, 80, 114), radius=8, fill=fill)
        draw.rectangle((43, 19, 54, 24), fill=(10, 10, 10))
        draw.rectangle((12, 50, 14, 64), fill=(153, 153, 153))
    return black, white


class PlateTests(unittest.TestCase):
    def test_recovers_partial_glass_and_notch(self):
        black, white = exposures((160, 128))
        black.putpixel((24, 30), (64, 0, 0))
        white.putpixel((24, 30), (191, 127, 127))
        plate = bake(black, white)
        self.assertEqual(plate.getpixel((49, 22)), (10, 10, 10, 255))
        self.assertEqual(plate.getpixel((60, 40))[3], 0)
        out = Image.alpha_composite(Image.new("RGBA", plate.size, "white"), plate)
        self.assertLessEqual(max(abs(a-b) for a,b in zip(out.getpixel((24, 30)), (191,127,127,255))), 1)

    def test_mismatched_exposures_fail(self):
        black, white = exposures((160, 128))
        for a, b in ((white, black), (black, black), (black, white.crop((0, 0, 150, 120)))):
            with self.subTest(size=b.size), self.assertRaises(ValueError):
                bake(a, b)

    def test_fractional_rate_with_quantized_clock(self):
        rate = Fraction(30000, 1001)
        ticks = [round(i * 1000 / rate) for i in range(100)]
        check_ticks(ticks, Fraction(1, 1000), rate)
        ticks[3] += 12
        with self.assertRaisesRegex(ValueError, "Off-cadence"):
            check_ticks(ticks, Fraction(1, 1000), rate)

    def test_dropped_or_repeated_presentation_times(self):
        for ticks in ([0, 1, 1, 3], [0, 1, 5, 6], [0, 1, 3, 4], [1, 2, 3], []):
            with self.subTest(ticks=ticks), self.assertRaises(ValueError):
                check_ticks(ticks, Fraction(1, 60), Fraction(60))

    def test_two_real_encodes_have_stable_frame_and_live_display(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            clip = folder / "take.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "testsrc2=size=64x96:rate=15:duration=1",
                            "-f", "lavfi", "-i", "sine=frequency=440:duration=1",
                            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(clip)], check=True)
            for w,h in ((192,128),(128,192)):
                with self.subTest(size=(w,h)):
                    plate_path = folder / f"{w}.png"
                    bake(*exposures((w,h))).save(plate_path)
                    master = folder / f"{w}.mp4"
                    compose(clip, plate_path, master, "30")
                    self.assertEqual(verify(master, f"{w}x{h}", "30", 30, audio=True), 30)
                    with self.assertRaisesRegex(ValueError, "Expected 31"):
                        verify(master, f"{w}x{h}", "30", 31)
                    samples = []
                    for time in ("0", "0.8"):
                        png = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", time, "-i", str(master),
                                                      "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"])
                        with Image.open(io.BytesIO(png)) as frame:
                            self.assertLess(max(frame.getpixel((49, 22))[:3]), 30)
                            self.assertGreater(min(frame.getpixel((13, 56))[:3]), 120)
                            samples.append(frame.crop((25, 35, 70, 100)).tobytes())
                    self.assertNotEqual(*samples)
