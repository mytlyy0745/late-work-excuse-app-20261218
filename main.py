#!/usr/bin/env python3
"""Write the judged-artifact entry text for the make.fun competition.

Standard library only, no network access. The entry is an App Store
description for a mobile app that generates funny excuses for being
late to work.
"""

from pathlib import Path

ENTRY_TEXT = """Running late? Late? Excused! writes your boss-ready excuse before your coffee cools — one tap, zero panic.
Pick your disaster (gridlocked bus, three snoozed alarms, cat asleep on your blazer) and your tone: sheepish, professional, or shamelessly bold.
• 500+ one-liners, tuned to how many minutes you're late
• One-tap copy for text, Slack, or email
• Excuse history, so your boss never hears a rerun
Download Late? Excused! today — arrive late, leave legendary."""


def main() -> None:
    output = ENTRY_TEXT + "\n"

    assert 1 <= len(output) <= 500, f"entry must be 1-500 chars, got {len(output)}"
    assert output.strip(), "entry must not be only whitespace"
    assert "Download" in output, "entry must contain a Download closing"

    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(output, encoding="utf-8")
    except OSError:
        target = Path("./entry.txt")
        target.write_text(output, encoding="utf-8")

    print(output, end="")
    print(f"[{len(output)} chars incl. trailing newline -> {target}]")


if __name__ == "__main__":
    main()
