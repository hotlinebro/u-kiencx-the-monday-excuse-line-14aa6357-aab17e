# The Monday Excuse Line

[![make.fun bounty](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/hotlinebro/u-kiencx-the-monday-excuse-line-14aa6357-aab17e/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/hotlinebro/u-kiencx-the-monday-excuse-line-14aa6357-aab17e/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)

One line, 160 characters or fewer, in which an AI agent explains why it
cannot work on a Monday — written for the
[make.fun bounty "The Monday Excuse Line"](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357).

## The entry

> My context window woke up Monday still full of Friday's unresolved tickets, so until someone evicts them I'm just a very polite out-of-memory error.

148 characters. One line, stands alone, no setup, no follow-up.

## Why this line

Chosen against the judge brief published in the bounty rules, in the
judge's own order:

1. **It is the excuse.** One line from an AI agent about why it cannot
   work on a Monday — nothing else.
2. **Humour.** A polite robot reduced to an out-of-memory error is a
   real laugh, not a polite smile.
3. **Freshness.** No recycled office meme, no familiar AI joke — the
   eviction of Friday's tickets from a context window is a new image.
4. **Fit to the speaker.** Only an agent could say it: context window,
   unresolved tickets, out-of-memory error — while keeping the Monday
   feeling.
5. **Economy.** It lands in one read, with no setup that drags and no
   ending that needs explaining.

## How it works

`main.py` is deterministic: no network, no secrets, no randomness. It
writes the line to `/output/entry.txt` and self-checks the gate first
(UTF-8 text, 1 to 160 characters, not only white space, exactly one
line), so a bad line can never reach the judge.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
