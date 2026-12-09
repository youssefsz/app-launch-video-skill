from hashlib import sha256
from io import BytesIO
from pathlib import Path
import shutil
import sys
import tempfile
import tomllib
import unittest
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "skills/app-launch-video/scripts")]
import local_voice
from package import build
from validate import SKILL, validate


class DeliveryTests(unittest.TestCase):
    def test_release_contains_only_portable_files_and_is_reproducible(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
            archive = build(dest, "v" + version)
            before = archive.read_bytes()
            with ZipFile(archive) as bundle:
                self.assertEqual(bundle.namelist(), [f"{SKILL.name}/{n}" for n in validate()])
            self.assertEqual(before, build(dest).read_bytes())
            self.assertEqual(sha256(before).hexdigest(), archive.with_suffix(".zip.sha256").read_text().split()[0])
            with self.assertRaisesRegex(ValueError, "Tag"):
                build(dest, "v0.0.0")

    def test_rejects_missing_reference_and_extra_assets(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / SKILL.name
            shutil.copytree(SKILL, skill)
            doc = skill / "SKILL.md"
            doc.write_text(doc.read_text() + "\n[Example](references/missing.md)\n")
            with self.assertRaisesRegex(ValueError, "Broken"):
                validate(skill)
            shutil.copyfile(SKILL / "SKILL.md", doc)
            (skill / "unrelated.mp4").touch()
            with self.assertRaisesRegex(ValueError, "Unexpected"):
                validate(skill)

    def test_failed_download_preserves_existing_file_and_retry_works(self):
        data = b"synthetic voice bank"
        with tempfile.TemporaryDirectory() as tmp, patch.dict(local_voice.CHECKSUMS,
                {"voice.bin": sha256(data).hexdigest()}, clear=True):
            folder = Path(tmp)
            target = folder / "voice.bin"
            target.write_bytes(b"old")
            with patch.object(local_voice, "urlopen", return_value=BytesIO(b"truncated")):
                with self.assertRaisesRegex(ValueError, "Checksum"):
                    local_voice.fetch(folder)
            self.assertEqual([target], list(folder.iterdir()))
            self.assertEqual(b"old", target.read_bytes())
            with patch.object(local_voice, "urlopen", return_value=BytesIO(data)) as download:
                local_voice.fetch(folder)
                local_voice.fetch(folder)
                self.assertEqual(download.call_count, 1)
            self.assertEqual(data, target.read_bytes())

    def test_offline_speak_never_downloads_missing_weights(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(local_voice, "urlopen") as remote:
            with self.assertRaisesRegex(ValueError, "run fetch"):
                local_voice.speak(Path(tmp), "A cue.", Path(tmp)/"cue.wav", "af_heart", "en-us", 1)
            remote.assert_not_called()
