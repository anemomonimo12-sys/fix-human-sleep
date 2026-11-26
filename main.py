#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note.

Writes one line of patch notes announcing that human sleep has been fixed
to /output/entry.txt.
"""

import os

ENTRY_LINE = (
    "Fixed a bug where sleep took 45 minutes to load while users "
    "stared at the ceiling; now boots instantly."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
