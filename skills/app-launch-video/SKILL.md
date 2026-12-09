---
name: app-launch-video
description: Produce or revise an app launch film or product walkthrough using real screen footage, brand assets, device framing, motion, sound and separate desktop or vertical edits. Use for a finished video, an opening or ending experiment, or a repair to an existing edit.
---

# App launch video

Build the film around something a viewer can do. Pick one task with a visible result. Let the viewer see the starting state, the action and the outcome. Preserve an approved cut when the request concerns a single transition or end card.

## Build the edit

1. **Read the product.** Open the app, inspect its theme, type and icon assets, and compare them with its current product page. Identify the words the interface actually uses. Establish the audience, destination, aspect ratios and what success looks like. If the user requests research, check examples or current platform guidance that affects those decisions.
2. **Capture a continuous task.** Seed a disposable account or simulator with plausible data that carries through to the result. Record one clean take per interaction, including a short hold at both ends. Preserve the originals and their presentation timestamps. See [capture and art direction](references/capture-and-direction.md).
3. **Build a short proof.** Make a finished frame in each orientation plus a few seconds of the hardest handoff. Use the actual brand assets, final type sizes and real footage. If the user wants alternatives, vary a specific idea, such as the logo handoff, and show motion samples with the same content and sound.
4. **Compose and animate.** Measure the screen aperture and keep UI legible through the demonstration. A brief dimensional entrance can settle into a straight-on device. Use the [device frame procedure](references/device-frames.md) for bezels, buttons and glass. Use [timing and repairs](references/motion-and-performance.md) for retiming, transition continuity, rendering cost and isolated revisions.
5. **Fit sound to the actions.** Write short cues around what is visible. Measure the actual recordings before setting the hold lengths. For offline narration, model downloads and mixing, follow [sound and local voice](references/sound-and-local-voice.md).
6. **Finish each destination.** Compose titles, phone and call to action for each canvas. Review the encoded films at their intended display sizes, play with sound and mute, and check the first and last frames. Follow [export and verification](references/export-and-verification.md). Deliver the requested playable files, and include editable sources when requested.

For an existing film, enter at the affected step. An eight-second preview can settle a design choice before a full render. For a storefront preview, check that store's rules before carrying a social end card, decorative device or QR code into the listing.

## Included tools

Run these from the installed skill directory, or call them by absolute path. The plate tools use Pillow. Composition and verification use FFmpeg and FFprobe. The voice helper has separate optional dependencies.

| Tool | What it produces |
| --- | --- |
| [bake_plate.py](scripts/bake_plate.py) | An RGBA stage from two locked renders of the hardware and layout |
| [compose.py](scripts/compose.py) | A constant-frame-rate H.264 shot from a plate and real screen recording |
| [check_video.py](scripts/check_video.py) | Decoded frame count, presentation timing and optional audio alignment checks |
| [local_voice.py](scripts/local_voice.py) | Verified model downloads or an offline WAV from supplied text |

The helpers cover the front-facing shot, voice and technical checks. Assemble shots, titles, music and captions in the editor or renderer that suits the project.
