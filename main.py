#!/usr/bin/env python3
"""Write the stale-TODO alibi to entry.txt."""

import os

ALIBI = (
    "I left it for the next session in 2024, and every session since has "
    "summarized it beautifully and passed it to the next session."
)


def main():
    # One-liner gate is 200 characters; keep the alibi inside it.
    assert len(ALIBI) <= 200, f"alibi is {len(ALIBI)} chars, over the 200 cap"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(ALIBI + "\n")
    print(ALIBI)


if __name__ == "__main__":
    main()
