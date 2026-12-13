"""Entry writer for the 400-line config excuse bounty.

The submitted joke lives in the LINE constant below. This module
validates that the line obeys the one-line, 160-character budget,
then writes it to the grading output path and echoes it to stdout.
Only the Python standard library is used.
"""

from pathlib import Path

LINE = (
    "Hello is hardcoded, World is feature-flagged, the space has an "
    "on-call rotation — the other 397 are fear formatted as YAML; "
    "v1 printed Goodbye."
)

MAX_LENGTH = 160
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Raise AssertionError unless *line* fits the entry rules."""
    if len(line) > MAX_LENGTH:
        raise AssertionError(
            f"LINE is {len(line)} chars, limit is {MAX_LENGTH}"
        )
    if "\n" in line or "\r" in line:
        raise AssertionError("LINE must be a single line")


def main() -> None:
    """Validate LINE, persist it as entry.txt, and print it."""
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
