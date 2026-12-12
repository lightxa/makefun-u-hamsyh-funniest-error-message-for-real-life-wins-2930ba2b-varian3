"""Write one single sentence error message for an everyday problem.

The text is fixed and original, with no input, randomness, or network.
It is written as UTF-8 to /output/entry.txt for the competition gate.
"""

import os

ENTRY = (
    "Error 409 CONFLICT: new password matches the old one "
    "you have forgotten three times this year."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
