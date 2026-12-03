#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes exactly one 101-character line to /output/entry.txt: the dog
locked the car from inside, took the driver's seat, and looked ready
to approve the speaker's leave.
"""

import os

ENTRY = "Sorry I'm late—my dog locked the car from inside, took my seat, and looked ready to approve my leave."
MAX_CHARS = 120


def validate_entry(entry: str) -> None:
    """Fail loudly if the line would miss this bounty's sealed gate."""
    # Gate guard: UTF-8 text, 1-120 characters, not only whitespace.
    # The em dash counts as one character, so the line is 101 characters /
    # 103 UTF-8 bytes.
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-120 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    # The excuse must name the lateness up front so it stays on subject
    # as a late-for-work excuse, whatever future edits do to the tail.
    assert entry.startswith("Sorry I'm late"), "entry must name the lateness"
    assert "approve my leave" in entry, "entry must keep the workplace payoff"
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
