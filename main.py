#!/usr/bin/env python3
"""Write the smoke detector's one-line restaurant review.

The line is fixed so two grading runs produce byte-identical output.
It sits inside the 180-character gate: a one-star review from the alarm
that screamed through the whole service.
"""
import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Dinner's ready when I scream: "
    "a cookbook fanned at me, every window open, "
    "'blackened' chicken now legally charcoal. They ordered pizza."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
