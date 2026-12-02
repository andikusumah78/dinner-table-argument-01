"""The Dinner Table Argument Line entry: one unpopular food opinion.

Writes the line to /output/entry.txt (UTF-8, 1-180 chars, single sentence).
Pure Python 3.13 stdlib, deterministic, no network.
"""

import os

LINE = (
    "Sambal is a crutch for cooks who can't season food, and any meal "
    "that needs it to taste good was never a good meal."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    assert text == text.strip() and text, "line must not be only whitespace"
    assert "\n" not in text and text.endswith("."), "entry must be one line ending with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
