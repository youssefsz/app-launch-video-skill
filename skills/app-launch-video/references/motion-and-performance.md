# Motion, pacing and render performance

## Separate capture time from render time

Inspect the input's presentation timestamps. Phone recorders may emit variable-frame-rate footage, including long holds on static views. Map each output frame's absolute time to its source timestamp. Interpreting a 30 fps take as 60 fps plays it twice as fast. The FFmpeg `fps` filter samples the original timeline at the requested output cadence. It can repeat an existing frame but cannot recover an interaction that never got recorded.

Animate graphics from frame index and delivery rate. Wait for the renderer to finish each sample. An offline render can take longer than real time and still produce a smooth film. A screen recording of a busy browser preview bakes preview lag into the deliverable.

## A transition that feels like one movement

Cut after the user's action registers. Hold the resulting state long enough to read it. For a home-to-form handoff, freeze the shell and background, align the status bar and glass, then animate only the screen content. If one take already includes a native push, trim to that push or replace the damaged segment; overlaying a second slide makes the navigation jump. A short opacity handoff between stable endpoints can work better than interpolating tiny text.

Use easing with zero velocity at each end, such as smoothstep on a clamped frame interval. Start at the last outgoing sample and finish at the exact incoming transform. Test a short segment with the actual codec and target frame rate. Inspect the frame before, at and after the join. Tune duration around the text and narration. If a viewer cannot read a changed price or state before the next tap, extend that hold first.

## Find the cause of a stutter

| Evidence | Next check |
| --- | --- |
| The raw recording pauses during a drag | Inspect the take by timestamp; recapture that action or use a truthful cut between states |
| The raw take is clean and the encoded join jumps | Look for a duplicate transition, a restarted clock or a mismatch in endpoint transforms |
| Motion advances unevenly at a nominal 60 fps | Inspect decoded timestamps and per-frame visual differences across the moving region |
| Only a device edge flashes | Isolate the hardware pass; check geometry depth, coverage and downsampling |
| A full-res file stutters in one player | Compare local native playback and a lower-bitrate proxy before changing the cut |

Cache static type, shell geometry and background plates. Stream frames to the encoder with backpressure. Render a short final-quality join before committing to full-length passes. For an approved edit, replace only the affected scene. Stream-copy unrelated segments only at compatible closed keyframes. Preserve stream parameters and time base, and verify decoded frames around both joins. A frame-accurate full re-encode from the editable project is simpler when those conditions do not hold.

Timing references: [FFmpeg fps and xfade filters](https://ffmpeg.org/ffmpeg-filters.html), [FFprobe frame inspection](https://ffmpeg.org/ffprobe.html).

## Assemble a two-shot proof

For a title-to-demo dissolve, first make a five-second branded opening and a five-second framed demo in the same dimensions. A logo-to-wordmark entrance can move one mark into the final lockup: anchor it to the same point in both layouts, fade the name into place, then let the first app screen settle before the first tap. Render this animation from an explicit frame clock in your existing editor, Blender or a code renderer such as [Remotion](https://www.remotion.dev/docs/render). Avoid animating the context a viewer needs to read.

This example overlaps two shots by 24 frames at 60 fps and uses a separately timed final mix. The resulting edit is 576 frames (9.6 seconds).

```sh
ffmpeg -n -i opening.mp4 -i demo.mp4 -i mix.wav \
  -filter_complex "[0:v]fps=60,trim=end_frame=300,settb=1/60,setpts=PTS-STARTPTS,setsar=1[a];[1:v]fps=60,trim=end_frame=300,settb=1/60,setpts=PTS-STARTPTS,setsar=1[b];[a][b]xfade=transition=fade:duration=0.4:offset=4.6[v];[2:a]apad,atrim=duration=9.6[mix]" \
  -map "[v]" -map "[mix]" -c:v libx264 -crf 17 -pix_fmt yuv420p \
  -c:a aac -ar 48000 -movflags +faststart proof.mp4
python scripts/check_video.py proof.mp4 --size 1920x1080 --fps 60 --frames 576 --audio
```

Each shot needs at least five seconds of material for this command. For a portrait proof, compose both portrait shots and pass their dimensions to the checker. Place music and voice against the overlapping timeline rather than the sum of untrimmed shot lengths.
