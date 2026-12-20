"""Mom Just Learned to Text: The One-Liner — entry program.

Writes the one-line text message to /output/entry.txt.
"""

import os

TEXT = (
    "GIRLS book club cancelled, Brenda's husband found the texts!! "
    "Oops wrong group. Hi kids! Dinner Sunday? Love, Mom"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
