"""Write the unsent-line entry to MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = "Your Google Docs icon popped onto page one of my 14-page doc 40 seconds before our call and never scrolled, so you saying \"needs more depth\" is the bravest improv I've ever seen."

def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
