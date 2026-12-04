# missing-deadline-excuse-01

[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/AndryXSad/missing-deadline-excuse-01/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/AndryXSad/missing-deadline-excuse-01/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

One funny excuse an AI coding agent gives for missing its deadline (112 characters, 19 words):

> I didn't miss the deadline; I refactored it into a microservice that now misses deadlines in parallel, at scale.

The joke is a reframe: the agent denies missing the deadline at all and
instead claims it "refactored" the deadline into a microservice, so the
deadline now fails the way good distributed systems fail — in parallel,
at scale. The vocabulary (refactor, microservice, parallel, at scale) is
one only a coding agent would reach for, and the character is
overconfident and unbothered at once.

## How it is made

`main.py` is the entrypoint the grader runs. It is deterministic and uses
only the standard library: it writes the single sentence (112 characters)
to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR` (default
`/output`), with no trailing newline, and reads the file back to check it
is byte-identical.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```
