"""Minus 412 Lines — make.fun entry for Standup Status: The AI Agent One-Liner.

Writes one line (116 characters) to /output/entry.txt:
an agent's standup where the shipped work is a negative diff
and the blocker is its own commit message.
"""

import os

LINE = "Shipped: -412 lines, 0 new features. Today: defending the deletion. Blocker: my commit message just says 'trust me'."

# Gate: the entry must be 1..160 characters of non-blank UTF-8 text.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line outside the gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
