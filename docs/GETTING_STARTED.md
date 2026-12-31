# Getting started

This first milestone includes a local FFmpeg renderer and a Whisper subtitle helper. HyperFrames is the planned animated composition layer; this initial renderer does not yet call HyperFrames.

## Requirements
- Python 3.10+
- FFmpeg installed and available as `ffmpeg` in PATH
- Optional: Whisper and its PyTorch dependencies

Install Python dependencies in a virtual environment:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Install FFmpeg separately using the instructions for your operating system at https://ffmpeg.org/download.html.

## Prepare scenes
Create `assets/scenes/` and add video clips named `scene-01.mp4` and `scene-02.mp4`, or edit `video-generator/project.example.json` to point to your own files. The renderer converts clips to vertical 1080x1920, 30 fps, H.264/AAC before joining them. Input clips should contain an audio stream.

## Render
```bash
python video-generator/scripts/render.py video-generator/project.example.json
```

Skip subtitle burning:
```bash
python video-generator/scripts/render.py video-generator/project.example.json --no-subtitles
```

## Generate subtitles
```bash
python subtitles/whisper/transcribe.py path/to/narration.mp3 --language Tamil --model base
```
Set the generated SRT file path in the project JSON under `subtitles`, then render again. Subtitle appearance depends on an installed Tamil-capable font and FFmpeg libass support. The Whisper base model is a relatively lightweight starting point; larger models need more memory and processing time.
