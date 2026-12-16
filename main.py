"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

Writes one funny line in the bed's voice (gate 1-280 chars) to
/output/entry.txt. Winner of the critique in CANDIDATES.md.
"""

import os

# Revision after local grade (134 chars, gate pass): "hit peak warmth"
# is tighter and more quotable than "has reached perfect warmth".
LINE = (
    "Five more minutes: my blanket just hit peak warmth, the pillow "
    "is holding your head hostage, and gravity voted unanimously."
)


def main() -> None:
    assert LINE.strip() == LINE and LINE
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(out, len(LINE))


if __name__ == "__main__":
    main()
