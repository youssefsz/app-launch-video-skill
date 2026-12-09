"""Fetch the pinned voice assets once, or synthesize a cue from the local cache."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

RELEASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
MODEL = "kokoro-v1.0.int8.onnx"
VOICES = "voices-v1.0.bin"
CHECKSUMS = {
    MODEL: "6e742170d309016e5891a994e1ce1559c702a2ccd0075e67ef7157974f6406cb",
    VOICES: "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
}


def matches(path, digest):
    if not path.is_file():
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == digest


def fetch(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for name, digest in CHECKSUMS.items():
        target = directory / name
        if matches(target, digest):
            continue
        with NamedTemporaryFile(dir=directory, delete=False) as staged:
            temp = Path(staged.name)
        try:
            with urlopen(f"{RELEASE}/{name}", timeout=60) as src, temp.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            if not matches(temp, digest):
                raise ValueError(f"Checksum mismatch for {name}")
            os.replace(temp, target)
        finally:
            temp.unlink(missing_ok=True)


def speak(directory, text, output, voice, lang, speed):
    for name, digest in CHECKSUMS.items():
        if not matches(directory / name, digest):
            raise ValueError(f"Missing or damaged {name}; run fetch first")
    if not text.strip() or not 0.5 <= speed <= 2:
        raise ValueError("Provide a spoken cue and a speed from 0.5 to 2.0")
    import onnxruntime as ort
    import soundfile as sf
    from kokoro_onnx import Kokoro

    options = ort.SessionOptions()
    options.intra_op_num_threads = min(os.cpu_count() or 1, 4)
    session = ort.InferenceSession(str(directory / MODEL), sess_options=options,
                                   providers=["CPUExecutionProvider"])
    engine = Kokoro.from_session(session, str(directory / VOICES))
    samples, rate = engine.create(text, voice=voice, speed=speed, lang=lang)
    with output.open("xb") as wav:
        sf.write(wav, samples, rate, format="WAV", subtype="PCM_16")
    print(f"{output}: {len(samples) / rate:.2f} seconds, {rate} Hz, voice {voice}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path.home()/".cache"/"app-launch-video"/"kokoro-v1")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("fetch", help="Download and verify the model and voice bank")
    cue = commands.add_parser("speak", help="Generate one WAV without fetching files")
    cue.add_argument("text")
    cue.add_argument("output", type=Path)
    cue.add_argument("--voice", default="af_heart")
    cue.add_argument("--lang", default="en-us")
    cue.add_argument("--speed", type=float, default=1.0)
    args = parser.parse_args()
    if args.command == "fetch":
        fetch(args.cache)
    else:
        speak(args.cache, args.text, args.output, args.voice, args.lang, args.speed)
