#!/usr/bin/env python3
"""Write one text from an empty desk mug at 3 PM."""

import os
from pathlib import Path

ENTRY = (
    "hi, 3:07pm, your mug. empty since 9:14, stuck by your keyboard, "
    "and i've seen all 37 tabs. one coffee refill buys my silence."
)


def output_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir)
    yield Path("/output")
    yield Path("./output")


def main():
    last_error = None
    for directory in output_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
