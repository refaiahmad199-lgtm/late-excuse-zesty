#!/usr/bin/env python3
import os
from pathlib import Path

LINE = "My bus driver stopped to help a man propose on the sidewalk, and I was morally required to stay for the yes."
MAX_CHARS = 160

def validated_line():
    if not 0 < len(LINE) <= MAX_CHARS or "\n" in LINE:
        raise ValueError("entry must be one non-empty line within the character gate")
    return LINE

def main():
    line = validated_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
