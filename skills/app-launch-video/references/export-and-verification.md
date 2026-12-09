# Export and verification

A common web/social pair is 1920×1080 and 1080×1920 H.264 MP4, 8-bit 4:2:0, SDR BT.709, AAC audio and a fast-start index. Choose the delivery rate to match the motion and source. A 60 fps container alone does not establish smooth motion. Keep clean masters before platform recompression. Check separate rules for an [Apple storefront preview](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/).

## Watch the encoded result

1. Inspect frame zero, the first interaction, each difficult cut and the last frame. Look for a blank opening, sliced or tiled marks, clipped titles, shifting controls and flickering thin edges. Review the social version at phone size with controls and captions in view.
2. Play every second in a native player. Use sound once and mute once. Confirm the story remains legible, timestamps move steadily, and speech and captions track the actual tap. Review a motion window frame by frame if it looks uneven.
3. Verify dimensions, frame count and presentation timestamps against the storyboard. The helper decodes the media and checks an optional audio track against picture start and end. It cannot recognize duplicated visual content, subjective smoothness or whether viewers can read a particular label.

```sh
python scripts/check_video.py desktop.mp4 --size 1920x1080 --fps 60 --frames 1800 --audio
python scripts/check_video.py vertical.mp4 --size 1080x1920 --fps 60 --frames 1800 --audio
```

These counts describe a 30-second example. Compute the expected count from the actual edit. Stream summaries can hide timing faults; inspect presentation timestamps from decoded frames when debugging.

## If the end card has a QR code

Use the public destination and test the redirect. Encode black modules on a solid light field with the required four-module quiet zone on every side. Scale by whole modules. Put a visible label or approved badge near the code so viewers know where it leads. Allow time to aim a camera. A four-second stationary hold is a useful first proof; measure it once the transition has fully settled.

Extract the *encoded* end card from each aspect ratio at several points in the hold. Test native size and a phone-width downscale using a phone camera or an independent reader such as Apple Vision or ZXing. Compare the decoded URL literally. For same-device viewing, a usable link in the post or description also helps. See [QR margins](https://www.qrcode.com/en/howto/code.html).

## Handoff

Name files by purpose, dimensions and revision. For an editable delivery include the render command, timing manifest, clean takes, approved art, font and music rights, captions and stems where distributable. Document models by release and voice identifier. Machine-local caches, credentials, customer data and model weights belong outside the project archive. On a revision, compare unaffected pictures and audio with the approved master. Keep publishing to an external account within the user's request.
