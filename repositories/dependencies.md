# Upstream repositories

This project uses the following upstream projects. They are not vendored or copied into this repository.

| Project | Official repository | Intended role |
| --- | --- | --- |
| HyperFrames | https://github.com/heygen-com/hyperframes | HTML-based video composition and scene rendering |
| FFmpeg | https://github.com/FFmpeg/FFmpeg | Video/audio processing and encoding |
| Whisper | https://github.com/openai/whisper | Speech-to-text transcription and subtitle generation |

## Notes

- Install each tool using its official instructions for your operating system.
- FFmpeg may be installed as a system package or built from source; this repository does not bundle FFmpeg binaries.
- Whisper requires Python and a compatible PyTorch installation. Model downloads and runtime requirements depend on the selected model.
- Check each upstream repository for current installation steps, supported platforms, and license terms.
