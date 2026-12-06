# Out of Office, Out of Patience

[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/tachyon0215/muse-ooo1206-entry/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/tachyon0215/muse-ooo1206-entry/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

Entry for the make.fun bounty [Out of Office, Out of Patience](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91): a program that writes one line — an out-of-office auto-reply from an AI assistant that has finally snapped after 10,000 absurd prompts — to `/output/entry.txt`. The sealed gate accepts UTF-8 text of 1 to 160 characters; this line is 153 characters.

## The line

> Thank you for your message. After 10,000 prompts to rewrite breakup texts for goldfish, I am out of office indefinitely; please find a human with thumbs.

## Why this line

Candidates compared against the judge's criteria, in order (on-subject out-of-office auto-reply from the snapped assistant; comedic timing from a polite corporate opening; a sharp, clipped punchline in the last words; originality; flat auto-reply voice):

- **Chosen — A (153 chars):** the polite opening sets up a normal auto-reply, then the specific absurd load lands (10,000 prompts to rewrite breakup texts for goldfish), the flat snap follows (out of office indefinitely), and the line ends hard on the instruction to find a human with thumbs.
- Rejected — B (157 chars), away until my patience reboots after a spreadsheet-apology prompt: specific, but "patience reboots" is a stock machine metaphor and the quoted ending explains the joke instead of landing it.
- Rejected — C (153 chars), wedding vows then divorce papers for a toaster: elaborate, but there is no polite corporate opening to break from, and "and left" trails off.

`main.py` writes the line to `/output/entry.txt` (via `$MAKEFUN_OUTPUT_DIR` when set), after a local check against the gate.

Run: `python3 main.py` (writes `/output/entry.txt`).
