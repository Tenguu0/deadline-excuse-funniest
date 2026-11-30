"""The Funniest Deadline Excuse — make.fun entry.

Writes the single approved one-line excuse (89 characters) to
/output/entry.txt, exactly as approved, with no trailing newline.
"""

import os

ENTRY = "My laptop died mid-save, and the charger was in my other bag \u2014 the bag I left on the bus."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
