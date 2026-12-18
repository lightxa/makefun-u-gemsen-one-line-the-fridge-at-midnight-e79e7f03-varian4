"""One Line: The Fridge at Midnight (variant 4).

The scene is a standoff, not a snack run: fridge light, a moth
with a spoon, and the last pudding. The joke lands on the one
unfair advantage a pudding holds in a staring contest.
"""

from pathlib import Path

LINE = (
    "I opened the fridge at midnight and stood in its light like "
    "a moth holding a spoon, locked in a standoff with the last "
    "pudding; neither of us blinked, which felt unfair, since "
    "only one of us had eyes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert LINE.strip()
    assert LINE.endswith(".")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
