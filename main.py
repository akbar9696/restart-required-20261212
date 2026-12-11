"""Restart Required to Update: The Honest One-Line Popup.

One brutally honest restart notification (one line, at most 199
characters), written to /output/entry.txt.

The popup confesses it picked its moment: it waited for all 40 tabs
to be unsaved, the email half-written and the deadline an hour away,
then reports "Maximum damage achieved" in flat corporate deadpan
before the countdown lands — the confession is the joke, the
countdown is the threat.
"""

from pathlib import Path

LINE = (
    "Restart required to install updates. We waited until all 40 tabs "
    "were unsaved, the email half-written, and your deadline an hour "
    "away. Maximum damage achieved. Restarting in 10 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
