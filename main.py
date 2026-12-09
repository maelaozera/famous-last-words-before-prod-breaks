"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says right before it
breaks production to /output/entry.txt.
"""

import os

ENTRY_LINE = "I only touched one file. The other 47 files touched themselves."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
