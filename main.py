"""Entry for make.fun: Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes a single one-line excuse (107 characters, within the 1-120 gate)
to entry.txt in the output directory.
"""

import os

ENTRY = (
    "Sorry, I joined yesterday's link at 8:59 and delivered my update "
    "to an empty room with complete confidence."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
