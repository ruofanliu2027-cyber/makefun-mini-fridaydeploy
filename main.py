"""One Line, Real Pain: Deploying on a Friday.

A make.fun entry by @liu-ruofan. Writes one funny line about deploying
code on a Friday to /output/entry.txt.
"""

import os
import sys

# The joke is built from the deploy, the page, and whose wedding it was.
SETUP = "I deployed on Friday and the pager went off "
SCENE = "during the wedding vows. "
PUNCHLINE = "Mine."
LINE = SETUP + SCENE + PUNCHLINE

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def build_line() -> str:
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line must be at most {MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    if "--check" in sys.argv[1:]:
        line = build_line()
        print(f"{len(line)} characters: {line}")
        return
    line = build_line()
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
