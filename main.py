"""The fern now outranks me.

A one-line confession for the make.fun bounty "The Resolution I
Already Broke": a New Year's resolution, and the exact way it
collapsed within forty-eight hours. The joke is an office story
told about a houseplant, because treating the plants like staff
was the whole problem in the first place.

Run it and it writes the line, and nothing else, to
/output/entry.txt. No input, no randomness, no network: the same
small humiliation every single time.
"""

from pathlib import Path

# The confession, built from its two beats so the turn stays
# visible: the solemn resolution first, then the fern's career.
RESOLUTION = "I resolved to stop treating houseplants like coworkers"
COLLAPSE = "by Jan 2, the fern had a promotion, a parking spot, and my weekends"

LINE = f"{RESOLUTION}; {COLLAPSE}."


def check(line: str) -> str:
    """Guard the bounty's one hard rule before anything ships.

    The gate accepts 1 to 160 characters of UTF-8 text. The
    fern's promotion fits comfortably; if a future edit ever
    gave it a corner office too, this stops the line here
    rather than at the scorer.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, limit is 160")
    if "\n" in line:
        raise ValueError("one funny line means one line")
    return line


def main() -> None:
    """Write the single line to the grader's output file."""
    out = Path("/output/entry.txt")
    check(LINE)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
