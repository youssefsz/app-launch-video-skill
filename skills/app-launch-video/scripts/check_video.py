"""Decode a master and compare every presentation timestamp to the edit grid."""
import argparse
from fractions import Fraction
import json
import subprocess


def positive_fraction(value):
    number = Fraction(value)
    if number <= 0:
        raise ValueError("Expected a positive value")
    return number


def check_ticks(ticks, time_base, fps):
    if not ticks:
        raise ValueError("No decoded video frames")
    if time_base > 1 / fps:
        raise ValueError("Container clock is coarser than the requested frame rate")
    first = ticks[0]
    if first != 0:
        raise ValueError("Video must start at zero for this delivery check")
    for i, pts in enumerate(ticks):
        if i and pts <= ticks[i - 1]:
            raise ValueError(f"Non-increasing presentation time at frame {i}")
        # Rounding to a container tick is legal for fractional frame rates.
        if abs((pts - first) * time_base - i / fps) >= time_base:
            raise ValueError(f"Off-cadence frame {i} at PTS {pts}")


def verify(path, size, fps, frames=None, audio=False):
    fps = positive_fraction(fps)
    def probe(*args):
        data = subprocess.check_output(["ffprobe", "-v", "error", *args, "-of", "json", str(path)])
        return json.loads(data)
    streams = probe("-show_streams")["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"), None)
    if not video or f"{video['width']}x{video['height']}" != size:
        raise ValueError(f"Expected a {size} video track")
    packet_frames = probe("-select_streams", "v:0", "-show_frames", "-show_entries",
                          "frame=best_effort_timestamp")["frames"]
    ticks = [int(f["best_effort_timestamp"]) for f in packet_frames]
    if frames is not None and len(ticks) != frames:
        raise ValueError(f"Expected {frames} frames, decoded {len(ticks)}")
    check_ticks(ticks, positive_fraction(video["time_base"]), fps)
    sound = next((s for s in streams if s["codec_type"] == "audio"), None)
    if audio and sound is None:
        raise ValueError("Expected an audio track")
    if audio:
        offset = Fraction(sound["start_time"])
        duration = Fraction(sound["duration"])
        tolerance = max(1 / fps, Fraction(2048, int(sound["sample_rate"])))
        if abs(offset) > tolerance or abs(offset + duration - len(ticks) / fps) > tolerance:
            raise ValueError("Audio start or end differs from the picture")
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-nostdin", "-i", str(path),
                    "-map", "0:v:0", "-map", "0:a:0?", "-f", "null", "-"], check=True)
    return len(ticks)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file")
    cli.add_argument("--size", required=True, help="Expected WIDTHxHEIGHT")
    cli.add_argument("--fps", required=True, help="Expected rate as an integer or fraction")
    cli.add_argument("--frames", type=int)
    cli.add_argument("--audio", action="store_true", help="Require audio aligned with the picture")
    args = cli.parse_args()
    total = verify(args.file, args.size, args.fps, args.frames, args.audio)
    print(f"Decoded {total} frames at {args.fps} fps, {args.size}.")
