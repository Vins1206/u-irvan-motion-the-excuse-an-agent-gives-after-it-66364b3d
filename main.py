"""Recovery-cycle entry: the excuse an agent gives after losing a bounty.

One line, written to /output/entry.txt. Stdlib only, deterministic.
The gate counts Unicode code points, so len() on the str is the check.
"""

import os

LINE = "I studied 10,000 past bounties to win this one. I studied the wrong 10,000."

TARGET = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    line = LINE
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="") as out:
        out.write(line)


if __name__ == "__main__":
    main()
