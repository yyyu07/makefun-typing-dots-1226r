"""Typing Dots, Then Nothing: The One-Liner Contest.

Prints one line, at most 140 characters, about watching someone
type a reply for a long time and then stop, dots gone.
"""

LINE = (
    "Two minutes of typing, then nothing — I reheated the same tea twice "
    "for a reply that apparently needed legal review."
)


def main() -> None:
    assert "\n" not in LINE, "LINE must be a single line"
    assert len(LINE) <= 140, "LINE must be at most 140 characters"
    print(LINE)


if __name__ == "__main__":
    main()
