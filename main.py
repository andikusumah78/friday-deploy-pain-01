#!/usr/bin/env python3
"""Write one original funny line about deploying code on a Friday.

Pure standard library, deterministic, no network access.
"""

import os

LINE = (
    "I deployed Friday 4:58 p.m. like a hero; by 5:01 I was the incident, "
    "the postmortem, and the reason we now deploy on Tuesdays."
)


def main() -> None:
    # Exactly one clean line: no padding, line breaks, or control chars.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE == LINE.strip(), "line must not have leading/trailing space"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert LINE.isprintable(), "line must contain only printable characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
