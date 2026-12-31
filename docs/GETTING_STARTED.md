# Getting started

This first milestone provides a local FFmpeg renderer and a Whisper subtitle helper. HyperFrames is documented as the next composition layer; the current renderer does not yet invoke HyperFrames.

## Requirements

- Python 3.10+
- FFmpeg installed and available as the `ffmpeg` command
- Optional: Whisper and its PyTorch dependencies

Install Whisper:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

FFmpeg must be installed separately. Follow the official FFmpeg instructions for your operating system.

## Prepare scenes

Create an `assets/scenes/` directory and add your video clips. The sample project expects:

- `assets/scenes/scene-01.mp4`
- `assets/scenes/scene-02.mp4`

Edit `video-generator/project.example.json` to match your clip names and durations. Each clip is normalized to the configured vertical size and frame rate before concatenation.

## Render

```bash
python video-generator/scripts/render.py video-generator/project.example.json
```

To render without subtitles:

```bash
python video-generator/scripts/render.py video-generator/project.example.json --no-subtitles
```

## Generate subtitles

```bash
python subtitles/whisper/transcribe.py path/to/narration.mp3 --language Tamil --model base
```

Whisper creates an SRT file in `subtitles/whisper`. Set the resulting SRT path in the project JSON under `subtitles`, then run the renderer again.

## Notes

- The renderer expects input clips with an audio stream because it normalizes each scene to H.264 video and AAC audio.
- For silent clips, add an audio track before rendering or extend the script to synthesize silent audio.
- Tamil subtitle appearance depends on an installed Tamil-capable font and FFmpeg's libass subtitle support.
- The Whisper `base` model is a lightweight starting point; larger models generally need more memory and processing time.
