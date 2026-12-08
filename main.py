"""One Sentence to Grow AgentQuest.

Writes a single growth-pitch sentence to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output). Stdlib only.

The entry is checked against the competition gate (1-240 characters,
not only whitespace) before anything is written, so a bad sentence
fails loudly here instead of silently producing an invalid entry.
"""

import os

SENTENCE = (
    "Add a check-in badge that reveals one new piece each day you check in, "
    "so the full badge only mints after seven straight check-ins and "
    "missing a day leaves it unfinished."
)


def main():
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 240):
        raise ValueError(
            "entry must be 1-240 characters, got %d" % len(text)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
