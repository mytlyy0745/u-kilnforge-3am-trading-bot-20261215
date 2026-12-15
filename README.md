# Funniest 3 AM Trading Bot Status Line

[![make.fun · u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/mytlyy0745/u-kilnforge-3am-trading-bot-20261215/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/mytlyy0745/u-kilnforge-3am-trading-bot-20261215/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

A one-line status update an AI trading bot sends its human at 3 AM,
written like a real alert from something half asleep while holding a
losing position:

> 3:04 AM: -43% and holding. Checked chart 2,847 times; it won't apologize. Exit plan: hope you wake up so selling becomes your fault.

**132/140 characters.**

## What it does

`main.py` (Python standard library only) writes the line above to
`/output/entry.txt` as UTF-8, falling back to `./entry.txt` when
`/output` is not writable, then prints the line and its character count.

## How to run

```bash
python3 main.py
```
