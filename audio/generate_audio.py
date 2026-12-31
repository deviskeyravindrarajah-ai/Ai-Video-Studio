#!/usr/bin/env python3
"""Generate free local AI sound effects or background music with Stable Audio 3."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("sfx", "music"), help="Generate a sound effect or music bed")
    parser.add_argument("prompt", help="Describe the sound in English")
    parser.add_argument("--duration", type=int, default=8, help="Length in seconds (1-120)")
    parser.add_argument("--output", default=None, help="Output WAV path")
    args = parser.parse_args()

    if not 1 <= args.duration <= 120:
        parser.error("--duration must be between 1 and 120 seconds")

    cli = shutil.which("stable-audio")
    if not cli:
        print(
            "Stable Audio 3 CLI not found. Install it from "
            "https://github.com/Stability-AI/stable-audio-3 and ensure "
            "'stable-audio' is on PATH. See docs/AUDIO_GENERATION.md.",
            file=sys.stderr,
        )
        return 2

    output = Path(args.output) if args.output else ROOT / "assets" / "audio" / f"generated-{args.kind}.wav"
    if not output.is_absolute():
        output = ROOT / output
    output.parent.mkdir(parents=True, exist_ok=True)

    model = "small-sfx" if args.kind == "sfx" else "small-music"
    command = [
        cli, "--model", model, "-p", args.prompt,
        "--duration", str(args.duration), "-o", str(output),
    ]
    print("+", " ".join(command), flush=True)
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as exc:
        print(f"Audio generation failed (exit {exc.returncode}).", file=sys.stderr)
        return exc.returncode or 1

    if not output.is_file():
        print("Generator finished but the output file was not found.", file=sys.stderr)
        return 1
    print(f"Generated audio: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
