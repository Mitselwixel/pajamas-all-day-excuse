#!/usr/bin/env python3
"""Write one excuse for wearing pajamas all day to entry.txt."""

import os

LINE = (
    "I meant to get dressed, but the cat fell asleep on my jeans, "
    "so it's pajamas by law today."
)


def main() -> None:
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
