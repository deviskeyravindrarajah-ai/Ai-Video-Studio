#!/usr/bin/env python3
"""Render a vertical scene-based video using FFmpeg.

Usage:
  python video-generator/scripts/render.py video-generator/project.example.json
  python video-generator/scripts/render.py video-generator/project.example.json --no-subtitles
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def run(command: list[str]) -> None:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, check=True)


def resolve(path: str) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else ROOT / candidate


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", help="Path to a project JSON file")
    parser.add_argument("--no-subtitles", action="store_true", help="Do not burn subtitles")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        print("Error: FFmpeg was not found. Install FFmpeg and add it to PATH.", file=sys.stderr)
        return 2

    project_path = resolve(args.project)
    if not project_path.is_file():
        print(f"Error: project file not found: {project_path}", file=sys.stderr)
        return 2

    config = json.loads(project_path.read_text(encoding="utf-8"))
    width = int(config.get("width", 1080))
    height = int(config.get("height", 1920))
    fps = int(config.get("fps", 30))
    scenes = config.get("scenes", [])
    if not scenes:
        print("Error: project must contain at least one scene.", file=sys.stderr)
        return 2

    output = resolve(config.get("output", "video-generator/output/final.mp4"))
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="ai-video-studio-") as temp_dir:
        temp = Path(temp_dir)
        normalized: list[Path] = []
        for index, scene in enumerate(scenes, start=1):
            source = resolve(scene["file"])
            if not source.is_file():
                print(f"Error: scene {index} file not found: {source}", file=sys.stderr)
                return 2
            target = temp / f"scene-{index:03d}.mp4"
            duration = scene.get("duration")
            vf = (
                f"scale={width}:{height}:force_original_aspect_ratio=increase,"
                f"crop={width}:{height},fps={fps},setsar=1,format=yuv420p"
            )
            command = ["ffmpeg", "-y", "-i", str(source)]
            if duration is not None:
                command += ["-t", str(float(duration))]
            command += [
                "-vf", vf, "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                "-ar", "48000", "-ac", "2", "-movflags", "+faststart",
                str(target),
            ]
            run(command)
            normalized.append(target)

        concat_file = temp / "concat.txt"
        concat_file.write_text(
            "".join(f"file '{p.as_posix()}'\n" for p in normalized),
            encoding="utf-8",
        )
        joined = temp / "joined.mp4"
        run([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
            "-c", "copy", str(joined),
        ])

        subtitle_value = None if args.no_subtitles else config.get("subtitles")
        if subtitle_value:
            subtitle_path = resolve(subtitle_value)
            if subtitle_path.is_file():
                # Use a forward-slash path and escape characters for FFmpeg's filter syntax.
                subtitle_filter_path = subtitle_path.as_posix().replace(":", r"\:").replace("'", r"\'")
                run([
                    "ffmpeg", "-y", "-i", str(joined), "-vf",
                    f"subtitles='{subtitle_filter_path}'",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "copy", "-movflags", "+faststart", str(output),
                ])
            else:
                print(f"Subtitle file not found; rendering without subtitles: {subtitle_path}")
                shutil.copy2(joined, output)
        else:
            shutil.copy2(joined, output)

    print(f"Done: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
