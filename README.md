# CrazyWazy Shorts

Finished "how it works" car part Shorts, plus the code that draws them.

- `videos/` holds one MP4 per day, named `YYYY-MM-DD-part-name.mp4`
- `tools/engine.py` is the shared look: colors, captions, labels, voice and render steps
- `tools/example_brakes.py` is a complete episode that uses it

## Making an episode

Copy `tools/engine.py` and your episode script into an empty work folder that also holds `kokoro-v1.0.onnx` and `voices-v1.0.bin`, then run:

1. `python3 episode.py tts` makes the voice files
2. `python3 episode.py still` makes `sheet.jpg`, two stills per scene, to check
3. `python3 episode.py all` renders the finished MP4
