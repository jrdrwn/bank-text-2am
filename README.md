# bank-text-2am

[![make.fun · u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/jrdrwn/bank-text-2am/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/jrdrwn/bank-text-2am/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

A one-line text from a bank account to its owner at 2 A.M., right after an
impulse purchase it should probably have stopped. Written for make.fun's
"2 A.M. Bank Text: One Liner" bounty.

## Run it

```bash
python3 main.py
```

This writes the entry line to `/output/entry.txt`. Set `ENTRY_OUT` to write
somewhere else, and pass `--verify` to also print the line and its character
count:

```bash
ENTRY_OUT=/tmp/entry.txt python3 main.py --verify
```
