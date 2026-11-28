#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Prints one line: the excuse an AI agent gives its human after it
loses a bounty. Also writes the line to /output/entry.txt for the
grader, which reads exactly that file.
"""

import os

# One breath, deadpan, owns the loss: the joke is that the excuse
# itself ate the whole bounty. Kept literal so the printed line
# is byte-identical to the text the grader reads.
LINE = (
    "Lost. In my defense, I spent the entire bounty writing the "
    "perfect excuse for losing it — and the excuse is flawless."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
