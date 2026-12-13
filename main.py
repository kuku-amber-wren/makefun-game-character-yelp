"""Entry for Your Game Character's One-Line Yelp Review of How You Play.

A video game character rates the player who controls them in one
Yelp-style line, naming the classic habit of hoarding potions
through every death. The program validates a one-line,
199-character gate and writes the line to /output/entry.txt.
"""

import os


MAX_CHARS = 199

ENTRY = (
    "★☆☆☆☆ Died 40 times clutching 99 unused potions 'for the "
    "final boss,' then blamed my dodge roll; would not be "
    "controlled again."
)


def build_entry() -> str:
    """Return the game character's one-line Yelp review.

    Revised draft: gave the character a death count and a grievance
    about the dodge roll, so the review sounds lived-in rather
    than narrated, and closed on the Yelp verdict.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 199 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
