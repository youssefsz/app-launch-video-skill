"""Check the portable skill, links and distribution boundary."""
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "app-launch-video"
FILES = {
    "LICENSE", "SKILL.md", "agents/openai.yaml",
    "references/capture-and-direction.md", "references/device-frames.md",
    "references/motion-and-performance.md", "references/sound-and-local-voice.md",
    "references/export-and-verification.md",
    "scripts/bake_plate.py", "scripts/compose.py", "scripts/check_video.py",
    "scripts/local_voice.py",
}


def validate(skill=SKILL):
    found = set()
    for entry in skill.rglob("*"):
        rel = entry.relative_to(skill)
        if "__pycache__" in rel.parts:
            continue
        if entry.is_symlink():
            raise ValueError(f"Unexpected symlink: {rel}")
        if entry.is_file():
            found.add(rel.as_posix())
    if found != FILES:
        raise ValueError(f"Unexpected or missing files: {sorted(found ^ FILES)}")
    entry = (skill / "SKILL.md").read_text()
    parts = entry.split("---\n", 2)
    if len(parts) != 3 or parts[0] or not parts[2].strip():
        raise ValueError("Skill entrypoint needs YAML frontmatter and instructions")
    meta = yaml.safe_load(parts[1])
    if meta["name"] != skill.name or not 1 <= len(meta["description"]) <= 1024:
        raise ValueError("Invalid portable skill metadata")
    for doc in skill.rglob("*.md"):
        for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", doc.read_text()):
            if link.startswith(("https://", "#")):
                continue
            target = (doc.parent / link.split("#")[0]).resolve()
            if not target.is_relative_to(skill.resolve()) or not target.is_file():
                raise ValueError(f"Broken or external local link in {doc.name}: {link}")
    ui = yaml.safe_load((skill / "agents/openai.yaml").read_text())["interface"]
    if "$" + skill.name not in ui["default_prompt"]:
        raise ValueError("Default prompt must mention the skill")
    return sorted(found)


if __name__ == "__main__":
    print(f"Validated {len(validate())} installable files.")
