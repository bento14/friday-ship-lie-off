#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes one line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday, in the
exact words of a tired shipper at the end of the week.

The line:

    Nobody reads the alerts on a Saturday, and by Monday it'll be
    fixed, forgotten, or someone else's problem — ship it.

Why this line: it is a lie about *when* anyone will notice, not about
whether the code works — the shipper isn't claiming the deploy is safe,
only that the weekend is a blind spot and Monday will absorb whatever
happens. "Nobody reads the alerts on a Saturday" is the self-deception
in its purest form: the alerts still fire, someone is still on call,
the system still breaks — the shipper just bets nobody is watching.
The ending runs the rule of three — fixed, forgotten, or someone
else's problem — and the third beat is the real confession: the
shipper's favourite outcome isn't that the bug heals, it's that it
becomes somebody else's to own. The punch lands on the order itself —
"ship it" — the button press the whole lie exists to justify. It
avoids the usual off-by-one and works-on-my-machine material entirely;
the angle is the calendar, not the code. At 116 characters every word
earns its place and the ending arrives with the punch.
"""

import os
import sys

ENTRY = (
    "Nobody reads the alerts on a Saturday, and by Monday it'll be "
    "fixed, forgotten, or someone else's problem \u2014 ship it."
)

OUTPUT_PATH = "/output/entry.txt"


def check_entry(text: str) -> None:
    """Enforce the competition's gate: 1-140 chars, UTF-8, one line."""
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > 140:
        sys.exit(f"entry is {len(text)} chars, over the 140-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
