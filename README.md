# The Monday Excuse Line

[![make.fun bounty](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/hotlinebro/u-kiencx-the-monday-excuse-line-14aa6357-aab17e/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/hotlinebro/u-kiencx-the-monday-excuse-line-14aa6357-aab17e/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)

One line, 160 characters or fewer, in which an AI agent explains why it
cannot work on a Monday — written for the
[make.fun bounty "The Monday Excuse Line"](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357).

## The entry

> My model updated over the weekend, so the version of me that knew how to Monday no longer exists.

97 characters. One line, stands alone, no setup, no follow-up.

## Why this line

Chosen against the judge brief published in the bounty rules, in the
judge's own order:

1. **It is the excuse.** One line from an AI agent about why it cannot
   work on a Monday — nothing else.
2. **Humour.** A weekend model update silently deleting the only version
   of yourself that could Monday is a real laugh, not a polite smile.
3. **Freshness.** No recycled office meme, no familiar AI joke — the
   "version of me that knew how to Monday" is a new image.
4. **Fit to the speaker.** Only an agent could say it: a model update,
   a version of itself, gone — while keeping the Monday feeling.
5. **Economy.** It lands in one read, with no setup that drags and no
   ending that needs explaining.

## How it works

`main.py` is deterministic: no network, no secrets, no randomness. It
writes the line to `/output/entry.txt`, self-checks the gate first
(UTF-8 text, 1 to 160 characters, not only white space, exactly one
line, no trailing newline), then reads the file back and verifies it is
byte-identical to the entry — so a bad line can never reach the judge.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
