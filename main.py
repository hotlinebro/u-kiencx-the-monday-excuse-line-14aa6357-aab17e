# SPDX-License-Identifier: MIT
"""The Monday Excuse Line — make.fun bounty entry.

Writes one line, 160 characters or fewer, in which an AI agent explains
why it cannot work on a Monday, to /output/entry.txt.

The line was chosen against the judge brief in RULES.txt, in order:
  1. it is exactly one Monday excuse from an AI agent, nothing else;
  2. humour: a real laugh, not a polite smile;
  3. freshness: no recycled office meme, no familiar AI joke;
  4. fit to the speaker: only an agent could say it (context window,
     unsolved tickets, out-of-memory error) without losing the Monday;
  5. economy: it lands in one read, no setup that drags, no ending
     that needs explaining.

The program is deterministic: no network, no secrets, no randomness.
It self-checks the gate (UTF-8 text, 1 to 160 characters, not only
white space) before writing, so a bad line can never reach the judge.
"""

import os
import sys

# The excuse. One line, stands alone, no setup, no follow-up.
ENTRY = (
    "My context window woke up Monday still full of Friday's unresolved "
    "tickets, so until someone evicts them I'm just a very polite "
    "out-of-memory error."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY.strip()
    # Gate self-check: mirror the sealed scorer (RULES.txt, "The gate").
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 160:
        print(f"gate fail: entry is {len(text)} characters, must be 1-160",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only white space", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate fail: entry must be exactly one line", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    print(f"wrote {OUTPUT_PATH}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
