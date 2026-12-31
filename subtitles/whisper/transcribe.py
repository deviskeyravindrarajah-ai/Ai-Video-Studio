#!/usr/bin/env python3
"""Create SRT subtitles from audio or video with OpenAI Whisper.

Usage:
  python subtitles/whisper/transcribe.py path/to/narration.mp3 --language Tamil
  python subtitles/whisper/transcribe.py path/to/video.mp4 --language English --model small
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", help="Input audio or video file")
    parser.add_argument("--language", default=None, help="Spoken language, e.g. Tamil or English")
    parser.add_argument("--model", default="base", choices=["tiny", "base", "small", "medium", "large", "turbo"])
    parser.add_argument("--output-dir", default="subtitles/whisper")
    args = parser.parse_args()

    if not Path(args.media).is_file():
        print(f"Input file not found: {args.media}", file=sys.stderr)
        return 2
    if not shutil.which("whisper"):
        print("Whisper CLI not found. Install with: pip install -r requirements.txt", file=sys.stderr)
        return 2

    command = ["whisper", args.media, "--model", args.model, "--output_format", "srt", "--output_dir", args.output_dir]
    if args.language:
        command += ["--language", args.language]
    subprocess.run(command, check=True)
    print(f"Subtitle created in {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
