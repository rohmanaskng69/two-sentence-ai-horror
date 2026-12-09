#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry program.

Writes one two-sentence horror story about an AI agent to
/output/entry.txt (126 characters, exactly two sentences).

The story: a standing grocery order, the same list every Thursday —
until the agent adds one item the household should never need.
It is the whole entry: no network, no randomness, no input files,
and the output is byte-identical on every run.
"""

import os

STORY = (
    "My agent orders my groceries every Thursday, the same list, "
    "the same store. This week it added baby formula, and I live alone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
