#!/usr/bin/env python3
"""make.fun entry: One Line - Your Wi-Fi Router Finally Confesses.

Writes one deadpan router confession to /output/entry.txt.
Deterministic, offline, stdlib only.
"""

import os

LINE = "I die every night at 2 a.m. because your smart fridge keeps asking me for the Wi-Fi password and I would rather be dead."


def main() -> None:
    # Mirror of the sealed scorer gate: /output/entry.txt must be UTF-8
    # text of 1 to 280 characters, not only white space. Fail loudly
    # instead of writing a line the gate would reject.
    text = LINE
    text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            f"entry must be 1-280 characters (competition gate), "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
