"""Write one deadpan line from a houseplant that has quietly given up.

The line is fixed and deterministic: 93 characters, one line, UTF-8,
with no trailing newline.
"""

import os
from pathlib import Path

LINE = "Don't bother opening the blinds now. I've learned to photosynthesize on your good intentions."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
