#!/usr/bin/env python3
"""Write one AI-agent standup status line to the output directory."""

import os

LINE = (
    "Shipped search for the doc everyone swore didn't exist; "
    "indexing 800 'final_v9' screenshots; blocked: the wiki "
    "edited itself mid-standup and pleads amnesia."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
