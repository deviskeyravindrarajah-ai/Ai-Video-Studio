#!/usr/bin/env python3
"""Create SRT subtitles from media using the Whisper command-line tool."""
import argparse, shutil, subprocess, sys
from pathlib import Path

def main() -> int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("media")
    p.add_argument("--language",default=None,help="e.g. Tamil or English")
    p.add_argument("--model",default="base",choices=["tiny","base","small","medium","large","turbo"])
    p.add_argument("--output-dir",default="subtitles/whisper")
    a=p.parse_args()
    if not Path(a.media).is_file():
        print(f"Input not found: {a.media}",file=sys.stderr); return 2
    if not shutil.which("whisper"):
        print("Whisper CLI missing. Run: pip install -r requirements.txt",file=sys.stderr); return 2
    cmd=["whisper",a.media,"--model",a.model,"--output_format","srt","--output_dir",a.output_dir]
    if a.language: cmd += ["--language",a.language]
    subprocess.run(cmd,check=True)
    print(f"SRT saved in {a.output_dir}")
    return 0

if __name__=="__main__": raise SystemExit(main())
