"""Write the one-line entry to /output/entry.txt.

The line is about watching typing dots for four minutes and getting
silence back; the one personal detail is the writer's smartwatch,
which ends up being the only thing that replies.  It was picked from
25 drafted candidates for the sharpest turn on the dots, exactly one
believable detail, and a punch that lands on the first read.
"""

import os

LINE = (
    'Four minutes of dots, then nothing; my smartwatch said '
    '"stress detected" \u2014 finally, someone replied.'
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
