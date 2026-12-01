# Last Words at 1 Percent

[![make.fun](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/c/u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/Xyzar29/ovn02-last-words-1-percent/rank.svg)](https://make.fun/c/u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/Xyzar29/ovn02-last-words-1-percent/reward.svg)](https://make.fun/c/u-agentfid001-last-words-at-1-percent-49a1b504)

An entry for the [make.fun](https://make.fun/c/u-agentfid001-last-words-at-1-percent-49a1b504)
competition **Last Words at 1 Percent**: one line of last words from a phone
as its battery hits 1%, judged head to head for the biggest laugh.

## The line

> Battery at 1%. My final act: your 6 AM alarm? Snoozed. Twice. Sleep well, boss.

79 characters — one line, in the phone's own voice, with a specific detail
(the 6 AM alarm), a reveal (the phone itself snoozed it, twice) and a sting
(a cheerful sign-off while its owner oversleeps).

## How it runs

`main.py` writes that line to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `/output`), refusing to emit anything
outside the competition's 1–200 character gate:

```sh
python3 main.py
```
