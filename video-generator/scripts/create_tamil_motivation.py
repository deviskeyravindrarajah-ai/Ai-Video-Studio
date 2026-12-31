#!/usr/bin/env python3
"""Build the Tamil motivational short locally with FFmpeg and free Edge TTS.

This creates a kinetic-typography video (not AI-generated live-action footage).
"""
from __future__ import annotations

import argparse
import asyncio
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "video-generator" / "output" / "unnal-mudiyum-tamil-motivation.mp4"
SRT = ROOT / "video-generator" / "output" / "unnal-mudiyum-tamil-motivation.srt"

NARRATION = (
    "எத்தனை முறை தோற்றாலும், உன் கனவை மட்டும் கைவிடாதே! "
    "உன்னை நம்புவதற்கு வேறு யாரும் தேவையில்லை. உன்னை நீ நம்பு! "
    "இன்று நீ படும் கஷ்டம், நாளை உன் வெற்றிக்கான அடித்தளம்! "
    "நினைவில் வை... உன் நேரம் வரும்! அதுவரை போராடு!"
)

SUBTITLES = """1
00:00:00,300 --> 00:00:07,700
எத்தனை முறை தோற்றாலும்... உன் கனவை மட்டும் கைவிடாதே!

2
00:00:08,000 --> 00:00:15,700
உன்னை நம்புவதற்கு வேறு யாரும் தேவையில்லை... உன்னை நீ நம்பு!

3
00:00:16,000 --> 00:00:23,700
இன்று நீ படும் கஷ்டம்... நாளை உன் வெற்றிக்கான அடித்தளம்!

4
00:00:24,000 --> 00:00:31,700
நினைவில் வை... உன் நேரம் வரும்! அதுவரை போராடு!

5
00:00:28,000 --> 00:00:31,900
விழுந்தும் எழுபவனே உண்மையான வெற்றியாளன்!
"""

PALETTES = [
    ("0x101827", "0x253b52", "0x6ca6c8"),
    ("0x152b2a", "0x28594b", "0x8ed5a8"),
    ("0x2a1d35", "0x56334e", "0xf2a65a"),
    ("0x102c3c", "0x236b70", "0xf5d88b"),
]


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=ROOT, check=True)


async def make_voice(path: Path) -> None:
    try:
        import edge_tts
    except ImportError as exc:
        raise RuntimeError("Install dependencies first: pip install -r requirements.txt") from exc
    communicate = edge_tts.Communicate(
        NARRATION, voice="ta-IN-ValluvarNeural", rate="-5%", pitch="-8%"
    )
    await communicate.save(str(path))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-voice", action="store_true", help="Render without spoken narration")
    parser.add_argument("--voice", default="ta-IN-ValluvarNeural", help="Edge TTS Tamil voice")
    parser.add_argument("--output", default=str(OUT), help="Output MP4 path")
    args = parser.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("Install FFmpeg (including ffprobe) and add it to PATH.", file=sys.stderr)
        return 2

    output = Path(args.output)
    if not output.is_absolute():
        output = ROOT / output
    output.parent.mkdir(parents=True, exist_ok=True)
    SRT.parent.mkdir(parents=True, exist_ok=True)
    SRT.write_text(SUBTITLES, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="tamil-motivation-") as tmp:
        temp = Path(tmp)
        clips = []
        for index, (base, accent, glow) in enumerate(PALETTES, start=1):
            clip = temp / f"scene-{index:02d}.mp4"
            # Abstract cinematic motion graphics: animated light bars over a dark gradient-like field.
            vf = (
                f"drawbox=x='mod(t*170,1080)':y=0:w=260:h=1920:color={accent}@0.22:t=fill,"
                f"drawbox=x=0:y='mod(t*230,1920)':w=1080:h=7:color={glow}@0.65:t=fill,"
                "vignette=PI/5,format=yuv420p"
            )
            run([
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-f", "lavfi", "-i", f"color=c={base}:s=1080x1920:r=30:d=8",
                "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "21", str(clip),
            ])
            clips.append(clip)

        concat = temp / "concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in clips), encoding="utf-8")
        silent_video = temp / "silent.mp4"
        run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-f", "concat", "-safe", "0", "-i", str(concat),
            "-c", "copy", str(silent_video),
        ])

        # Render Tamil captions with libass; the system needs a Tamil-capable font.
        srt_filter = SRT.resolve().as_posix().replace(":", r"\:")
        captioned = temp / "captioned.mp4"
        run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-i", str(silent_video), "-vf",
            f"subtitles=filename='{srt_filter}':force_style='FontSize=22,Alignment=2,MarginV=220,Outline=2,Shadow=1'",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
            "-an", str(captioned),
        ])

        audio_inputs = []
        if not args.no_voice:
            voice = temp / "voice.mp3"
            # Use requested voice name, while keeping the default Tamil male voice.
            async def generate() -> None:
                import edge_tts
                await edge_tts.Communicate(
                    NARRATION, voice=args.voice, rate="-5%", pitch="-8%"
                ).save(str(voice))
            asyncio.run(generate())
            audio_inputs += ["-i", str(voice)]

        # A soft synthesized ambient pad avoids bundling copyrighted music.
        music_expr = (
            "0.035*sin(2*PI*110*t)+0.025*sin(2*PI*164.81*t)+"
            "0.018*sin(2*PI*220*t)+0.012*sin(2*PI*329.63*t)"
        )
        audio_inputs += ["-f", "lavfi", "-i", f"aevalsrc={music_expr}:s=48000:d=32"]
        if args.no_voice:
            audio_filter = "[1:a]volume=0.55,afade=t=out:st=29:d=3[m]"
        else:
            audio_filter = (
                "[1:a]volume=1.0[voice];[2:a]volume=0.48,afade=t=out:st=29:d=3[music];"
                "[voice][music]amix=inputs=2:duration=longest:dropout_transition=2[a]"
            )
        if args.no_voice:
            audio_filter = audio_filter.replace("[1:a]", "[1:a]").replace("[m]", "[a]")
        run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-i", str(captioned), *audio_inputs,
            "-filter_complex", audio_filter,
            "-map", "0:v:0", "-map", "[a]",
            "-t", "32", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
            "-movflags", "+faststart", str(output),
        ])

    print(f"Video created: {output}")
    print(f"Subtitle file: {SRT}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (subprocess.CalledProcessError, RuntimeError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        raise SystemExit(1)
