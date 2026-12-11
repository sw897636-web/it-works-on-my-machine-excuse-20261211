"""It Works on My Machine: One Line Excuse.

Writes a single one-line excuse to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR). The line is fixed and deterministic.
"""

import os

LINE = "my laptop's cache was still warm from 9 a.m. and Priya watched it pass at 10:12"


def main() -> None:
    # The sealed gate rejects anything outside 1-200 chars or off one line,
    # so refuse to write a bad line rather than ship it.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
