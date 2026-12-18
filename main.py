#!/usr/bin/env python3
"""Write the judged-artifact entry text for the make.fun competition.

Standard library only, no network access. The entry is an App Store
description for a mobile app that generates funny excuses for being
late to work.
"""

from pathlib import Path

ENTRY_TEXT = """Late? Excused! turns running late into a boss-ready excuse you can send in 10 seconds — funny, believable, one tap.
Pick what went wrong (gridlocked bus, three snoozed alarms, cat asleep on your blazer), set minutes late, choose sheepish, professional, or shamelessly bold.
• 500+ one-liners matched to your delay and tone
• One-tap copy for text, Slack, or email
• History tracks excuses, so your boss never hears a rerun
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
