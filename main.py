"""Funniest Excuse for Sleeping Through Your Alarm — make.fun entry."""

import os

LINE = (
    "Sorry, my cat sat on my phone at 7:00, butt-snoozed the alarm, "
    "then fell asleep on the evidence. I woke at 9:43—she never moved."
)


def main() -> None:
    assert LINE == LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
