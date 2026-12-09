# Sound and local voice

Narrate the action that is currently visible. Record each cue separately so changing one label doesn't force a new read of the whole film. Mark the shot, text, pronunciation, voice, speed, language, start frame and measured WAV duration. Allow the last syllable to finish before the interface changes. Use the product's verified pronunciation.

## Run a voice model locally

The included helper supports [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx) with the [v1.0 quantized CPU model and voice bank](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0). Fetching the files requires a network connection. Once installed, synthesis reads the models from disk. No narration, screen capture or project text needs to leave the machine. The model and voices have their own upstream terms.

From the skill folder, with Python 3.12 and uv installed:

```sh
uv venv --python 3.12 .venv-voice
uv pip install --python .venv-voice/bin/python kokoro-onnx==0.6.1 soundfile==0.14.0
.venv-voice/bin/python scripts/local_voice.py fetch
.venv-voice/bin/python scripts/local_voice.py speak "Move the appointment to Friday." cue.wav --voice af_heart --lang en-us
```

Use an environment outside the installed skill if that directory is read-only. On Windows the environment's interpreter is under `Scripts`. The two assets total about 121 MB. The helper pins the release and checks both SHA-256 digests. Use `--cache PATH` before the subcommand for another model directory. If the model is missing during offline use, the speak command reports which file is needed. Other locally available voices, a human recording or a music-only cut are valid when they fit the brief.

## Mix and review

Use original or cleared music, with room in the midrange for the narrator. Time edits to the action first; place musical accents after the cut is readable. Leave gaps between phrases. Lower the music under speech with gain automation or sidechain compression. Listen on a phone speaker at normal volume and check that captions communicate the action with the sound off.

Render dialogue and music against the same edit clock and export the stereo mix at a common rate such as 48 kHz. Design the score's last note around the final hold. For a narration revision, keep the original music stem so it can continue through a longer line. Measure the actual final mix, including its true peak, and apply the delivery platform's target when specified.

```sh
ffmpeg -hide_banner -i final.mp4 -vn -af ebur128=peak=true -f null -
```

A spoken cue aligned to the wrong tap will pass a duration check. Review the picture and sound together, especially after an introductory shot is shortened. See [FFmpeg audio filters](https://ffmpeg.org/ffmpeg-filters.html#Audio-Filters).
