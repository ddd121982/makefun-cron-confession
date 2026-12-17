"""Cron confession: one monthly job, 43,200 firings.

Weighed three angles: timezone blame (worn out), a star
pun with no receipts, and counting the damage. 43,200 is
30 days times 24 hours times 60 minutes, so the number is
the evidence. The gate caps the line at 140 characters.
"""

import os

MINUTES_IN_A_MONTH = 30 * 24 * 60

# Apology at the end, but it apologises for nothing.
CONFESSION = (
    "I set it for monthly; it heard 'every minute' and sent "
    "43,200 reminders before breakfast. My bad, apparently."
)


def check_it(text):
    assert len(text) <= 140, len(text)
    assert f"{MINUTES_IN_A_MONTH:,}" in text
    return text


def put_it_down(text):
    folder = "/output" if os.access("/", os.W_OK) else "./output"
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)
    return destination


if __name__ == "__main__":
    line = check_it(CONFESSION)
    where = put_it_down(line)
    print(line)
    # Revised after a run: show headroom under the cap.
    print(f"({len(line)}/140 chars, {140 - len(line)} spare,"
          f" saved to {where})")
