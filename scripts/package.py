"""Build a reproducible installable ZIP and SHA-256 checksum."""
import argparse
import hashlib
from pathlib import Path
import tempfile
import tomllib
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from validate import ROOT, SKILL, validate


def build(destination, tag=None):
    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    if tag is not None and tag != "v" + version:
        raise ValueError(f"Tag must be v{version}")
    names = validate(SKILL)
    destination.mkdir(parents=True, exist_ok=True)
    archive = destination / f"{SKILL.name}-v{version}.zip"
    with tempfile.TemporaryDirectory(dir=destination) as tmp:
        candidate = Path(tmp) / archive.name
        with ZipFile(candidate, "w") as bundle:
            for name in names:
                info = ZipInfo(f"{SKILL.name}/{name}", (2020, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                bundle.writestr(info, (SKILL / name).read_bytes(), compress_type=ZIP_DEFLATED)
        with ZipFile(candidate) as bundle:
            bundle.extractall(tmp)
        extracted = Path(tmp) / SKILL.name
        validate(extracted)
        if any((extracted / n).read_bytes() != (SKILL / n).read_bytes() for n in names):
            raise ValueError("Archive content mismatch")
        candidate.replace(archive)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(f"{digest}  {archive.name}\n")
    return archive


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--tag")
    cli.add_argument("--out", type=Path, default=ROOT / "dist")
    args = cli.parse_args()
    print(build(args.out, args.tag))
