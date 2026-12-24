#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: before coffee, I put my keys in the fridge and "
    "spent ten minutes interrogating the milk."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
