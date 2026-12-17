"""Cron Job Confessions: A 140-Character One-Line Excuse - make.fun entry.

Variants considered (lessons check: 3 candidates, exact
number/time evidence, ending on action or dialogue, title
carries the hook):
1. cron star joke
2. 43,200 = minutes in a month (picked: exact number evidence)
3. blame the timezone

Gate: 1 to 140 characters in /output/entry.txt.
"""

import os

# Revised after first draft (lessons check): exact
# number/time evidence kept, ending lands on action.
ENTRY = "I set it for monthly; it heard 'every minute' and sent 43,200 reminders before breakfast. My bad, apparently."


def validate(text):
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip() == text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
