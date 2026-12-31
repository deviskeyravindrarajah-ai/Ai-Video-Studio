# Free AI sound and music generation

AI Video Studio uses **Stable Audio 3 Small** as an optional, locally-run generator:
- `small-sfx` creates sound effects from text prompts.
- `small-music` creates instrumental/background music from text prompts.
- Both small models are documented by the upstream project as CPU-capable and support clips up to 120 seconds. Generation speed depends on your computer.

This is free to run locally after setup: there is no per-generation API charge. Model downloads require storage and generation uses your computer's CPU/GPU. This is not a hosted one-click service.

## Install the generator

Follow the official installation instructions and model access/license terms:
https://github.com/Stability-AI/stable-audio-3

The upstream project currently uses `uv`. After installing it, clone the upstream repository and run its setup there:

```bash
git clone https://github.com/Stability-AI/stable-audio-3
cd stable-audio-3
uv sync
```

Make the upstream `stable-audio` command available on PATH (or run the generator from the same environment). Check the upstream README for current platform-specific setup and troubleshooting.

## Generate a sound effect

From the AI Video Studio repository root:

```bash
python audio/generate_audio.py sfx "Heavy footsteps on a wet stone floor, cinematic, close and detailed" --duration 8
```

## Generate background music

```bash
python audio/generate_audio.py music "Dark suspenseful cinematic ambient underscore, low strings and soft pulses, no vocals" --duration 30
```

Choose an output path:

```bash
python audio/generate_audio.py sfx "Rain hitting a metal roof" --duration 8 --output assets/audio/rain.wav
```

By default, files are written to `assets/audio/generated-sfx.wav` or `assets/audio/generated-music.wav`. The output directory is ignored by Git so generated audio is not accidentally committed.

## Prompting tips

- Write prompts in English; the upstream model documentation says English prompts work best.
- Describe the source, environment, mood, distance, and whether the sound should be continuous or a single event.
- Generate short clips for scene-specific Foley and longer clips for music beds.
- Generate several versions by changing the prompt slightly and choosing the best result.

## Licensing and responsible use

The Stable Audio 3 code repository is MIT-licensed, but the model weights are governed by the Stability AI Community License. Read and accept the current model terms before downloading or using generated audio, especially for monetized or commercial videos. “Free to run” does not mean every use is unrestricted. Keep a note of the model/version and license terms used for each published project.

Stable Audio 3 is not intended for speech/voice generation. Keep Whisper for transcription and use a separate TTS provider/model for narration.
