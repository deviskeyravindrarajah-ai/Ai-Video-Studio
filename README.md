# AI Video Studio

An open-source starter project for AI-assisted videos, including vertical Shorts/Reels, scene-based editing, speech transcription, subtitles, and rendering.

## Core tools
- [HyperFrames](https://github.com/heygen-com/hyperframes) — HTML/CSS/JavaScript video composition.
- [FFmpeg](https://github.com/FFmpeg/FFmpeg) — media processing, encoding, and export.
- [Whisper](https://github.com/openai/whisper) — multilingual speech recognition and subtitle generation.

This repository integrates upstream tools; it does not copy their source code.

## Implemented
- JSON scene manifest with clip order, duration, dimensions, frame rate, and optional SRT subtitles.
- FFmpeg renderer that normalizes clips to vertical video and joins them into MP4.
- Whisper helper to generate SRT subtitles.
- Setup guide: [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md).

## Project structure
```text
.
├── README.md
├── requirements.txt
├── repositories/dependencies.md
├── docs/{GETTING_STARTED.md,roadmap.md}
├── video-generator/
│   ├── project.example.json
│   ├── scripts/render.py
│   └── output/
└── subtitles/whisper/transcribe.py
```

## Status
The first local render/transcription pipeline is in place. HyperFrames animated composition and an end-to-end sample video are next.

Review each upstream dependency's license and usage terms before redistribution or deployment.
