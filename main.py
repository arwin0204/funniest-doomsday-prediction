#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line to /output/entry.txt: the predicted doomsday and a
short funny reason. The day and the joke are one idea -- 29 February only
exists once every four years, so the leap day itself comes to collect the
overtime it is owed.
"""

import datetime
import os

ENTRY = (
    "Friday, 29 February 2092: the leap day shows up to collect four years "
    "of unpaid overtime, and Earth can't afford the bill."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    # The committed day must be a real calendar date, on the weekday named.
    day = datetime.date(2092, 2, 29)
    assert day.strftime("%A") == "Friday", "weekday mismatch"
    assert text.startswith(day.strftime("%A, %d %B %Y")), "date mismatch"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
