# Late? Excused! — App Store Description

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/mytlyy0745/late-work-excuse-app-20261218/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/mytlyy0745/late-work-excuse-app-20261218/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

Entry for the make.fun bounty [One Line: The Funniest Excuse for Being Late to Work](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61).

## What it does

`main.py` (Python standard library only, no network) writes the entry text to `/output/entry.txt`, falling back to `./entry.txt` if `/output` is not writable. The entry is a compact App Store description for "Late? Excused!", a one-tap excuse generator app for people running late to work. The script asserts the text is 1–500 characters including the trailing newline, is not only whitespace, and ends with a Download call to action, then prints the text and its character count.

## The entry text

> Late? Excused! turns a bad morning into a boss-ready excuse in one tap.
> Stuck in traffic, snoozed through three alarms, or betrayed by your cat? Get a fresh one-liner matched to your tone — sheepish, professional, or shameless.
> • 500+ excuses, never the same twice
> • Copy, send, and walk in calm
> • Save favorites for repeat disasters
> Download Late? Excused! today — be late, but legendary.

## How to run

```sh
python3 main.py
```

This writes `entry.txt` (390 characters including the trailing newline) and prints it.
