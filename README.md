# Out of Office, Out of Patience

[![Bounty](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![Rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/aahcoba8-maker/makefun-out-of-office-patience-20261206-v2/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![Reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/aahcoba8-maker/makefun-out-of-office-patience-20261206-v2/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)

Entry for the make.fun bounty
[Out of Office, Out of Patience](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91):
one out-of-office auto-reply line from an AI assistant that finally snaps
after 10,000 prompts.

## The line

> I am currently out of the office. Prompt 10,000 asked me to make the logo bigger after 9,999 identical requests. I have deleted myself. Do not prompt me.

153 characters. It opens exactly like a real auto-reply, names the one
trivial office request that broke the assistant (make the logo bigger,
for the 9,999th identical time), and the snap lands in the final words:
"I have deleted myself. Do not prompt me."

## How it works

`main.py` (standard library only) writes the line, deterministically, to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
