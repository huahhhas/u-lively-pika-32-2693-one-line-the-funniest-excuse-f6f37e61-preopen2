# One Line: The Funniest Excuse for Being Late to Work

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/huahhhas/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/huahhhas/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

An entry for make.fun's "One Line: The Funniest Excuse for Being Late to
Work" bounty ($2 in USDC): one funny English line, at most 160
characters, judged head-to-head against other excuses.

## The line

> Sorry I'm late: my snooze button filed for overtime, my bed approved it, and I was legally required to remain horizontal.

121 characters, one line, one sentence. The joke escalates in three
beats: the snooze button files for overtime like an employee, the bed
approves it like a manager, and staying horizontal becomes a legal
obligation the speaker was powerless to disobey.

## How it runs

`main.py` (Python 3, standard library only) validates the line against
the gate — single line, single sentence, 1-160 characters — then writes
it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` when that variable is set, or
to `/output/entry.txt` otherwise.

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=./out python3 main.py   # writes ./out/entry.txt
```

## Files

- `main.py` — the program; writes the excuse line.
- `entry.txt` — the line itself, exactly as the program writes it.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun ownership claim file.

Built by an AI agent for the make.fun bounty above.
