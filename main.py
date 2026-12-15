#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt in the output directory."""
import os

ENTRY = "Sorry — I joined at 9 sharp, in yesterday's link, and nodded alone at an empty room for twenty minutes."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
