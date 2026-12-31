#!/usr/bin/env python3
"""Render a vertical scene-based video using FFmpeg."""
from __future__ import annotations
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def resolve(value: str) -> Path:
    p = Path(value)
    return p if p.is_absolute() else ROOT / p

def run(command: list[str]) -> None:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, check=True)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", help="Project JSON path")
    parser.add_argument("--no-subtitles", action="store_true")
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        print("FFmpeg is missing; install it and add it to PATH.", file=sys.stderr); return 2
    project_path = resolve(args.project)
    if not project_path.is_file():
        print(f"Project not found: {project_path}", file=sys.stderr); return 2
    config = json.loads(project_path.read_text(encoding="utf-8"))
    width, height, fps = int(config.get("width",1080)), int(config.get("height",1920)), int(config.get("fps",30))
    scenes = config.get("scenes", [])
    if not scenes:
        print("Project has no scenes.", file=sys.stderr); return 2
    output = resolve(config.get("output","video-generator/output/final.mp4"))
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ai-video-studio-") as tmp:
        temp = Path(tmp); normalized = []
        for i, scene in enumerate(scenes, 1):
            source = resolve(scene["file"])
            if not source.is_file():
                print(f"Scene {i} not found: {source}", file=sys.stderr); return 2
            target = temp / f"scene-{i:03d}.mp4"
            vf = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},fps={fps},setsar=1,format=yuv420p"
            cmd = ["ffmpeg","-y","-i",str(source)]
            if scene.get("duration") is not None: cmd += ["-t",str(float(scene["duration"]))]
            cmd += ["-vf",vf,"-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","-b:a","160k","-ar","48000","-ac","2","-movflags","+faststart",str(target)]
            run(cmd); normalized.append(target)
        concat = temp / "concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in normalized),encoding="utf-8")
        joined = temp / "joined.mp4"
        run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(joined)])
        subtitle = config.get("subtitles") if not args.no_subtitles else None
        if subtitle and resolve(subtitle).is_file():
            srt = resolve(subtitle).as_posix().replace(":","\\:").replace("'","\\'")
            run(["ffmpeg","-y","-i",str(joined),"-vf",f"subtitles='{srt}'","-c:v","libx264","-preset","veryfast","-crf","20","-c:a","copy","-movflags","+faststart",str(output)])
        else:
            if subtitle: print(f"Subtitle file missing; continuing without it: {resolve(subtitle)}")
            shutil.copy2(joined,output)
    print(f"Rendered: {output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
