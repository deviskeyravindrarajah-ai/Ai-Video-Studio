# Tamil motivational short — உன்னால் முடியும்!

This project builds a 32-second, 9:16 Tamil motivational short from the repository.

## What it creates
- Four 8-second animated abstract background scenes (1080×1920, 30 fps).
- Tamil subtitles burned into the video.
- Tamil male narration using the free Edge TTS endpoint.
- A soft synthesized ambient music bed (no bundled copyrighted track).
- Final MP4: `video-generator/output/unnal-mudiyum-tamil-motivation.mp4`.

**Visual note:** This is a kinetic-typography / motion-graphics version, not photorealistic AI footage. To use Google Flow footage instead, generate four 8-second clips and assemble them with the existing FFmpeg renderer.

## Requirements
- Python 3.10+
- FFmpeg with libass support and ffprobe
- Internet access for Edge TTS narration

Install and run from the repository root:
```bash
python -m pip install -r requirements.txt
python video-generator/scripts/create_tamil_motivation.py
```

Optional:
```bash
python video-generator/scripts/create_tamil_motivation.py --no-voice
python video-generator/scripts/create_tamil_motivation.py --voice ta-IN-PallaviNeural
```

If Tamil letters render as boxes, install a Tamil Unicode font (for example Noto Sans Tamil) and ensure FFmpeg's libass can find it. Edge TTS requires internet access. Generated media is local and excluded from Git.
