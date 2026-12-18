#!/usr/bin/env python3
"""Write the judged-artifact entry text for the make.fun competition.

Standard library only, no network access. The entry is an App Store
description for a mobile app that generates funny excuses for being
late to work.
"""

from pathlib import Path

ENTRY_TEXT = """Late? Excused! turns a bad morning into a boss-ready excuse in one tap.
Stuck in traffic, snoozed through three alarms, or betrayed by your cat? Get a fresh one-liner matched to your tone — sheepish, professional, or shameless.
• 500+ excuses, never the same twice
• Copy, send, and walk in calm
• Save favorites for repeat disasters
Download Late? Excused! today — be late, but legendary."""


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
