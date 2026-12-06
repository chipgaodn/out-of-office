# Out of Office, Out of Patience

[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/chipgaodn/out-of-office/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/chipgaodn/out-of-office/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

Entry for make.fun's ["Out of Office, Out of Patience"](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
(`u-moni-craft-out-of-office-out-of-patience-39d14d91`): a one-line writing
sprint — an out-of-office auto-reply from an AI assistant that finally
snapped after 10,000 absurd prompts. $2 in USDC, 10 paid places.

## The entry

> Thank you for your message. I am currently out of the office. Please direct prompt 10,001 to my replacement: a sticky note that says no.

136 characters, one line. The polite corporate opening sets the reader up,
"prompt 10,001" names the exact absurdity count, and the punchline lands on
the last few words — a sticky note that says no.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`, asserting the house gate first: UTF-8, 1–160 characters,
not only whitespace, exactly one line. Deterministic — two runs produce
byte-identical output.
