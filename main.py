#!/usr/bin/env python3
"""Write one original funny line about deploying code on a Friday.

Pure standard library, deterministic, no network access.
"""

import os

LINE = (
    "Friday 4:58 p.m. deploy: by 5:01 my weekend was a war room, "
    "my dinner was cold, and 'quick fix' had its own Jira epic."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
