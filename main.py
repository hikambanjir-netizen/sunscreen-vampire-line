"""Sell sunscreen to a vampire, in one line.

The entry is a single deterministic line written to
``$MAKEFUN_OUTPUT_DIR/entry.txt``. Pure standard library, no network,
no model calls, no reading anything outside this file.
"""

import os

LINE = (
    "One dab and the sun stops being your ex: SPF 50 lets a vampire "
    "do the school run at 8 a.m. without bursting into flames in "
    "front of the other parents."
)


def main() -> None:
    # The sealed gate wants 1-199 UTF-8 characters on a single line.
    assert 1 <= len(LINE) <= 199, "line outside the 1-199 char gate"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
