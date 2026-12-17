"""Write the entry text: one polite line after deleting production.

The apology owns the mistake plainly, offers to stay and rebuild
every table by hand, and finds its comedy in the small courtesy of
labeling the delete key "do not trust" after a catastrophic blunder.

Run with no arguments to write the line to /output/entry.txt.
Run with --check to validate the line and report its character
count against the limit without writing any output.
"""

import os
import sys

LINE = (
    "Please forgive me — I wiped prod by mistake; I have labeled "
    "my delete key \"do not trust\" and will stay to rebuild every "
    "table by hand."
)
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str, max_chars: int = MAX_CHARS) -> None:
    """Raise ValueError unless `line` is a single line within the limit.

    The entry gate accepts exactly one line of 1 to `max_chars`
    characters, so empty text, embedded newlines, and overlong
    text are all rejected with a message naming the actual problem.
    """
    if not line:
        raise ValueError("entry line is empty; it must be at least 1 character")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line, without newlines")
    if len(line) > max_chars:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {max_chars} limit"
        )


def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    validate(LINE)
    if "--check" in args:
        print(f"OK: {len(LINE)}/{MAX_CHARS} characters, single line")
        return
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
