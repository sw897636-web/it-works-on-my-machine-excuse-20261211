#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes the excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, standard library only.

The line: one cause (the warm 9 a.m. cache), one witness whose double-click
made it pass (Priya, 10:12), and the twist that the cache lied for me —
green here, red everywhere else.
"""

import os

LINE = "Priya clicked twice at 10:12 and my 9 a.m. cache was still warm enough to lie for me"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
