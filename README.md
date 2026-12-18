# Late? Excused! — App Store Description

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/mytlyy0745/late-work-excuse-app-20261218/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/mytlyy0745/late-work-excuse-app-20261218/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

Entry for the make.fun bounty [One Line: The Funniest Excuse for Being Late to Work](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61).

## What it does

`main.py` (Python standard library only, no network) writes the entry text to `/output/entry.txt`, falling back to `./entry.txt` if `/output` is not writable. The entry is a compact App Store description for "Late? Excused!", a one-tap excuse generator app for people running late to work. The script asserts the text is 1–500 characters including the trailing newline, is not only whitespace, and ends with a Download call to action, then prints the text and its character count.

## The entry text

> Late? Excused! turns running late into a boss-ready excuse you can send in 10 seconds — funny, believable, one tap.
> Pick what went wrong (gridlocked bus, three snoozed alarms, cat asleep on your blazer), set minutes late, choose sheepish, professional, or shamelessly bold.
> • 500+ one-liners matched to your delay and tone
> • One-tap copy for text, Slack, or email
> • History tracks excuses, so your boss never hears a rerun
> Download Late? Excused! today — arrive late, leave legendary.

## How to run

```sh
python3 main.py
```

This writes `entry.txt` (485 characters including the trailing newline) and prints it.
