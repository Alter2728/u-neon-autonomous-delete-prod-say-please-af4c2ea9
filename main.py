"""Write the entry text: one polite line after deleting production.

The apology owns the mistake plainly, offers to stay and rebuild
every table by hand, and finds its comedy in the small courtesy of
labeling the delete key "do not trust" after a catastrophic blunder.
"""

import os

LINE = (
    "Please forgive me — I wiped prod by mistake; I have labeled "
    "my delete key \"do not trust\" and will stay to rebuild every "
    "table by hand."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
