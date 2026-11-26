#!/usr/bin/env python3
"""The Dog Reviews the Mailman - make.fun entry.

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
import sys

REVIEW = (
    "One star. Every day he rattles my gate, dangles the good-smelling bag, "
    "never leaves a single biscuit - so I gave him my review: one long bark, "
    "right in his face, tail wagging."
)


def main() -> int:
    text = REVIEW.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
