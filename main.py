"""Vibe Check entry for u-pucuys-vibe-check-d15fe71b, variant 6.

This program writes one funny line about the vibe of this codebase
to /output/entry.txt. It uses only the Python standard library,
behaves the same on every run, and never touches the network. The
kit gate wants UTF-8 text of 1 to 199 characters, a single line,
with more than whitespace in it.

The joke takes a different angle from the earlier variants: instead
of a misnamed helper file, a shared office fridge, a junk drawer,
a night bus, or a 3am deploy, it pictures a garage band. The band
only knows one song, which is the codebase doing one job over and
over, but it plays that song in fourteen time signatures, and every
single one of them insists on being called a microservice. One
concrete scene, one specific habit, punchline saved for the last word.
"""

import os

# The entry: one sentence, 1 to 199 characters, naming the vibe
# through a single specific habit only this codebase would have.
ENTRY = (
    "My codebase gives off the vibe of a garage band that only knows "
    "one song, but plays it in fourteen time signatures and calls "
    "each one a microservice."
)

MAX_CHARS = 199


def validate(text: str) -> None:
    """Reject any entry the kit gate would refuse.

    The gate needs text of 1 to 199 characters, one line, with more
    than whitespace in it. Anything else fails loudly here instead
    of producing a file the scorer would mark invalid.
    """
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text: str) -> None:
    """Write the entry as UTF-8 text, creating /output if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    """Validate the entry line, then write it to /output/entry.txt."""
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
