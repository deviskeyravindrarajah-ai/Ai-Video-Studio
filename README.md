# AI Video Studio

An open-source starter project for creating AI-assisted videos, including vertical Shorts/Reels, with scene-based editing, voice transcription, subtitles, and final rendering.

## Core tools

- **[HyperFrames](https://github.com/heygen-com/hyperframes)** — programmatic, HTML-based video composition and scene layouts.
- **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** — media processing, encoding, audio/video assembly, and export.
- **[Whisper](https://github.com/openai/whisper)** — speech recognition and subtitle/transcript generation.

These are upstream dependencies; this repository documents and integrates them rather than copying their source code.

## Project layout

```text
.
├── README.md
├── repositories/
│   └── dependencies.md
├── docs/
│   └── roadmap.md
├── video-generator/
│   ├── scripts/
│   ├── templates/
│   └── output/
├── subtitles/
│   └── whisper/
└── rendering/
    └── ffmpeg/
```

## Intended first workflow

1. Write a short script and split it into scenes.
2. Prepare or generate one visual clip per scene.
3. Transcribe spoken audio with Whisper and create subtitle files.
4. Compose scenes, titles, and subtitles with HyperFrames.
5. Render the finished video with FFmpeg.

## First target

A vertical 9:16 video suitable for YouTube Shorts, Instagram Reels, and Facebook Reels. Scene duration and language are configurable; an initial test can use short 8-second scenes.

## Status

Starter structure and dependency documentation. Integration scripts and the first sample video are the next milestones.

## Licensing

Each dependency has its own license and usage conditions. Review the upstream project licenses before redistributing or deploying them.
