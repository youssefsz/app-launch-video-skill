# Build a device frame that holds up in motion

Use the product's existing store-frame artwork or a licensed device asset that matches the recording. Check aspect ratio, front camera, safe areas, button side and model name. A generic CSS iPhone shell may have a different display ratio. Capture the simulator screen without its desktop window chrome. Avoid rendering both the captured camera cutout and an added one.

## Static or straight-on walkthrough

A single baked plate keeps the bezel, switches, highlights, shadow and title layout fixed. Composite only the recording behind its screen opening. This also lets the wide and vertical compositions use different placement without changing the recording.

1. Lay out the frame at delivery resolution or higher. A licensed [Devices.css](https://github.com/picturepan2/devices.css) frame is one starting point. Pin the version, retain its attribution and inspect the chosen model. Use its actual screen container to set the aperture.
2. Capture the identical opaque stage twice as lossless RGB PNGs. Fill just the display with pure black for one image and pure white for the other. Keep the glass, buttons, cutout, shadow, camera, font loading, pixel ratio and background identical. Disable animations and wait for assets before taking either screenshot. For a CSS frame, change the display element's background and hide its content in both exposures. Keep bezel and cutout siblings visible.
3. Run the commands below. The difference between the exposures measures how much screen light reaches each pixel. It preserves subpixel corners and translucent glass. Inspect the PNG's alpha channel for one open screen and opaque hardware. For an angled entrance use the separate procedure below.
4. Render per canvas. If the recording and opening disagree in aspect ratio, investigate the model, point-to-pixel ratio and capture crop. The sample compositor preserves aspect ratio and pads the image. A visible band is a signal to check the inputs.

```sh
python scripts/bake_plate.py stage-black.png stage-white.png wide-plate.png
python scripts/compose.py take.mov wide-plate.png wide-shot.mp4 --fps 60
```

Use a single connected rectangular display for this helper. A notch or interior camera island is fine. If the mask encloses multiple devices or a second transparent object, provide separate mattes and compose in the editor.

## Dimensional entrance

A flat image rotated in perspective has no sidewall. Use genuine 3D geometry, or a licensed multi-angle device render, when the audience will see the edge. Derive the face, inset glass, bevel and switch dimensions from one reference. Give switches actual thickness and clear depth separation from the sidewall. Use a fixed broad light so the edge reads during the turn.

Attach the screen, buttons and glass to one transform. Texture the live screen on the front plane, clipping it to the same aperture at every angle. Keep the recording upright. Animate camera or device rotation on the delivery frame clock, then settle at the exact front-facing pose used in the walkthrough.

If the buttons shimmer, isolate a one-second orbit with a solid screen. Inspect adjacent frames at 100%. Coincident faces suggest depth fighting. Subpixel geometry that pops as the angle changes suggests aliasing. Separate or remove overlapping surfaces; use multisampling or supersampling and downsample once. If the shell keeps flickering after the camera settles, bake the stationary pose and compare two consecutive edge crops.
