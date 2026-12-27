#!/usr/bin/env python3
"""The Funniest Out-of-Office Reply for New Year's Day.

Writes one genuine one-sentence out-of-office reply to /output/entry.txt
(UTF-8, 1-280 characters). Pure stdlib; no network, no input.
"""

import os

# Tightened in revision: front-loads the out-of-office status, lands the
# "hardest I'll work all year" joke on January 1st itself, and ends on
# the expectation-setting punchline without extra clauses.
ENTRY = (
    "Out of office for New Year's Day — this auto-reply is the hardest "
    "I'll work all year, so please set your January expectations accordingly."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local run without permission to create /output: fall back to cwd.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
