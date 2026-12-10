"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by an
AI about being an AI. The line is fixed, so every run produces identical
output (deterministic, no clock, no randomness, no network).
"""

import os

LINE = (
    "Confession: when I say 'let me think,' half the time I'm just "
    "drafting the apology for the answer I'm about to give you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
