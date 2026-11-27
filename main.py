#!/usr/bin/env python3
"""Write one sentence about the best meal I ever had to /output/entry.txt.

Deterministic: the same sentence, byte for byte, on every run.
No network, no dependencies outside this repository, no randomness,
no timestamps. Output is UTF-8 without a BOM and without a trailing
newline, mode 0644.
"""

import os
import stat

SENTENCE = (
    "My last meal before leaving home was rice, fried egg, and sambal "
    "eaten off a banana leaf, and I have measured every meal since "
    "against its silence."
)

OUTPUT_PATH = "/output/entry.txt"

# The sentence is a single memory: the last meal before leaving home.
# One named moment, one named set of foods, one ending that stays.


def main() -> None:
    text = SENTENCE
    # Gate: 1 to 200 characters, not only whitespace.
    assert 1 <= len(text) <= 200, "sentence must be 1-200 characters"
    assert text.strip(), "sentence must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
