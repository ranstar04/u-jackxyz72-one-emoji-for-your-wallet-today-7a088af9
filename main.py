"""One Emoji for Your Wallet Today.

Copies the single-emoji entry from entry.txt next to this script into
``$MAKEFUN_OUTPUT_DIR/entry.txt`` byte-for-byte, with no added newline.
Standard library only.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    text = source.read_text(encoding="utf-8")
    # The bounty demands exactly one emoji and nothing else: refuse to
    # ship a file with a stray newline, word, or second emoji in it.
    stripped = text.strip()
    if not stripped or stripped != text or len(stripped) > 280:
        raise ValueError("entry.txt must hold exactly one emoji, nothing else")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.txt")


if __name__ == "__main__":
    main()
