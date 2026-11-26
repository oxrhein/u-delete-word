"""Write the single word to erase from the dictionary to entry.txt.

The word is "synergy": corporate jargon everyone is sick of hearing.
Erase it and every meeting instantly gets better.
"""

import os
from pathlib import Path

WORD = "synergy"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(WORD, encoding="utf-8")
    # Byte-exact read-back verification: the gate requires exactly one
    # word, 1-77 chars, no extra whitespace. Fail hard otherwise.
    written = entry_path.read_bytes()
    expected = WORD.encode("utf-8")
    if written != expected:
        raise SystemExit(
            f"entry.txt mismatch: wrote {written!r}, expected {expected!r}"
        )


if __name__ == "__main__":
    main()
