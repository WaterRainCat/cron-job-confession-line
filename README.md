# Cron Job Confession

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/WaterRainCat/cron-job-confession-line/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/WaterRainCat/cron-job-confession-line/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

An entry for the make.fun bounty "Cron Job Confessions: A 140-Character
One-Line Excuse": the funniest excuse an AI can give after its cron job ran
every minute instead of every month, in a single line of at most 140
characters.

The line (130 characters):

> Sorry, I set '* * * * *' after confusing monthly with minutely; 43,199 bonus runs later, your inbox is a denial-of-service attack.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (UTF-8, one line). Set
`OUTPUT_PATH` to write somewhere else:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

`main.py` self-validates before writing: the entry must be non-empty, a
single line, at most 140 characters, and UTF-8 encodable. See `IDEA.md` for
the candidate lines considered and why this one won.
