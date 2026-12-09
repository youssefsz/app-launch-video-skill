# App Launch Video Skill

[![Validate](https://github.com/youssefsz/app-launch-video-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/youssefsz/app-launch-video-skill/actions/workflows/validate.yml)

A portable skill for agents producing app launch films. It starts with a real product task, captures that task on screen, and builds an edit around the app's typography, colors and controls. The same instructions work with Codex, Claude Code and other agents that read the Agent Skills format.

[Download the skill](https://github.com/youssefsz/app-launch-video-skill/releases/latest) · [Read the workflow](skills/app-launch-video/SKILL.md) · [Contribute](CONTRIBUTING.md)

## What you can ask for

- “Make desktop and vertical launch videos that show someone completing their first task in this app.”
- “The side buttons flicker when the phone turns. Find the cause and fix that shot.”
- “Keep the approved walkthrough. Give me three different five-second endings.”
- “Narrate the tutorial locally and include the voice model and settings in the handoff.”

## Inside the skill

| Production step | Reference |
| --- | --- |
| Pick a story, seed a demo and capture real UI | [Capture and art direction](skills/app-launch-video/references/capture-and-direction.md) |
| Bake a CSS or illustrated device frame, or build a dimensional entrance | [Device frames](skills/app-launch-video/references/device-frames.md) |
| Repair choppy joins and shimmering buttons | [Motion and performance](skills/app-launch-video/references/motion-and-performance.md) |
| Download a local voice model, record cues and mix music | [Sound and local voice](skills/app-launch-video/references/sound-and-local-voice.md) |
| Verify timing, dimensions, sound, QR codes and playback | [Export and verification](skills/app-launch-video/references/export-and-verification.md) |

Four included Python helpers bake a device plate, composite a recording, check a finished film and generate narration locally. Agents can also use an existing NLE, 3D renderer or motion project.

## Install

Download and extract the versioned ZIP from [Releases](https://github.com/youssefsz/app-launch-video-skill/releases/latest), or use the complete `skills/app-launch-video/` directory from a checkout. Install the directory, including its scripts and references. From a repository checkout on macOS or Linux:

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
cp -R -n skills/app-launch-video ~/.agents/skills/
cp -R -n skills/app-launch-video ~/.claude/skills/
```

These commands are for a first install. To update, compare or back up local edits and replace the complete skill directory with the selected release.

| Agent | User-wide location | Try it |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/app-launch-video/` | `$app-launch-video` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/app-launch-video/` | `/app-launch-video` |
| [Other compatible hosts](https://agentskills.io/specification) | The host's skill search path | Load `SKILL.md` and resolve links relative to it |

Open a fresh agent session if its skill index was loaded before installation. For a shared or hosted project, use the corresponding project-level `.agents/skills/` or `.claude/skills/` path.

## Runtime

Reading the guidance requires no software beyond an agent that can read Markdown. The two plate helpers use Python 3.11+ and Pillow. The compositing and delivery checks use FFmpeg with libx264 and FFprobe on PATH. Install Pillow in your media environment with `python -m pip install Pillow`. Local voice synthesis has a separate [Python 3.12 setup](skills/app-launch-video/references/sound-and-local-voice.md). No weights, licensed hardware images or sample app footage ship in the ZIP.

## Validate and package

Contributors need [uv](https://docs.astral.sh/uv/) and FFmpeg. From the repository root:

```sh
uv run --locked python scripts/validate.py
uv run --locked python -m unittest discover -s tests -v
uv run --locked python scripts/package.py
```

Tests generate short video and audio fixtures, composite them in both orientations, inspect decoded pixels and timestamps, and exercise model-cache and release behavior. CI runs these checks on pushes and pull requests. Version tags publish a reproducible skill ZIP and its SHA-256 checksum. [Behavioral evaluation cases](evals/scenarios.md) cover decisions that need human or agent review.

The skill and its scripts are [MIT licensed](LICENSE). Product assets, music, third-party frames and voice weights retain their upstream terms.
