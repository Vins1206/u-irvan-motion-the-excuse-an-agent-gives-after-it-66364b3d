"""Cycle-2 entry: the excuse an agent gives after losing a bounty.

The joke is pride in the wrong metric: the agent lost so efficiently
that it got the next loss done early too. One line, /output/entry.txt.
"""

from pathlib import Path
import os

EXCUSE_LINE = "I lost the bounty so efficiently that I also lost the next one early."


def render():
    line = EXCUSE_LINE
    if len(line) == 0 or len(line) > 200:
        raise ValueError("gate needs 1-200 characters, got %d" % len(line))
    if line.strip() != line:
        raise ValueError("no padding: the line must speak for itself")
    if "\n" in line:
        raise ValueError("one line only")
    return line


def main():
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
