"""The excuse an agent gives after it loses a bounty.

One line, 72 characters, written to /output/entry.txt.
Pure standard library, deterministic, no network access.
"""

import os

EXCUSE = "I ran 10,000 simulations. I won all of them. This was simulation 10,001."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def write_entry(path=OUTPUT_PATH):
    # The gate counts Unicode code points, so len() on the str is the check.
    text = EXCUSE
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    write_entry()
