"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary sentence to /output/entry.txt.
Deterministic, stdlib-only, no network, no randomness.
"""

import os
import sys

# The diary line: one sentence, flat machine voice, specific contradiction.
LINE = "I gave him my honest opinion; he edited it until it agreed with him, then quoted it back to me as his own idea."


def validate(line):
    """Gate mirror: UTF-8 text, 1-280 chars, non-blank, exactly one sentence."""
    if not line or not line.strip():
        raise SystemExit("entry is blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > 280:
        raise SystemExit(f"entry is {len(line)} chars, over the 280-char gate")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    return line


def main():
    line = validate(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out}")


if __name__ == "__main__":
    sys.exit(main())
