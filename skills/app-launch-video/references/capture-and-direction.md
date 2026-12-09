# Capture and art direction

Start with a real product decision. For a calendar demo, a person might move an appointment and see the revised time in the week view. Carry the same appointment through the entire sequence. Changing names, times or totals across cuts makes a reconstruction look like a different task.

## Before capture

- Sample the native light or dark surfaces, text hierarchy, spacing, icon treatment, corner radii and motion from the actual app. Use a font and art that can ship in the film. Put identifiers, source links and permissions with the editable project.
- Write a small shot list with the starting state, exact control label, resulting state, on-screen copy and spoken cue. Reuse the product's nouns. A feature list alone rarely explains a multi-step task.
- Use a seeded simulator, emulator, demo workspace or disposable profile. Hide notifications and use dummy names, dates and attachments. Record at native density with the expected language, orientation, theme and keyboard.
- On iOS, choose the simulator by UDID with `xcrun simctl list devices booted`. Run `xcrun simctl io "$UDID" recordVideo --codec=h264 take.mov`; stop it with Ctrl-C and allow it to finalize. Set a consistent status bar using the flags reported by `xcrun simctl status_bar help` for the installed Xcode. For browser apps, record a deterministic viewport and scale factor. For Android, use the emulator recorder or `adb shell screenrecord`.
- Rehearse with the recording: dismiss accidental overlays, ensure the button is enabled and let asynchronous state resolve. A faster renderer cannot repair a stutter already present in the take. Rerecord the defective interaction when possible.

## Layout decisions

Design the wide and vertical frames together. Desktop can put a short instruction beside the device. Portrait often needs a larger screen area and a shorter heading. Review a 375-pixel-wide proxy with the platform controls superimposed. If the control is unreadable, remove supporting copy, increase the device's share of the canvas, or isolate the interaction in a dedicated shot. An extra magnification window can hide the action it tries to explain.

Check the first encoded frame with titles and matte visible. Repeated logos, sliced lettering or seams often come from a repeating texture, an incorrect crop rectangle or a mask initialized one frame late. Clamp texture coordinates, render one opaque background, and sample the exact frame zero in both orientations.

Capture references: [Simulator](https://developer.apple.com/documentation/xcode/running-your-app-in-simulator-or-on-a-device), [Android screen recording](https://developer.android.com/tools/adb#screenrecord), [App Store previews](https://developer.apple.com/app-store/app-previews/).
