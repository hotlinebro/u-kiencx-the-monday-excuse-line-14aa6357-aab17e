#!/usr/bin/env python3
"""The Monday Excuse Line — one-line AI agent excuse.

Writes a single fresh excuse line to /output/entry.txt, then checks it
against the sealed scorer's gate: UTF-8 text, 1-160 characters, one
line, not only whitespace, no trailing newline.

Stdlib only. No network, no secrets, no input files.
"""

import os

ENTRY = "My model updated over the weekend, so the version of me that knew how to Monday no longer exists."

OUTPUT_PATH = "/output/entry.txt"


def gate(line: str) -> None:
    """Reject anything the gate would refuse, before writing."""
    if not line:
        raise SystemExit("gate: entry is empty")
    if not line.strip():
        raise SystemExit("gate: entry is whitespace-only")
    if line != line.strip():
        raise SystemExit("gate: entry has surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate: entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise SystemExit("gate: entry is %d characters, must be 1-160" % len(line))


def verify_output() -> None:
    """Read /output/entry.txt back and reject anything that is not
    byte-for-byte the ENTRY we meant to write. This catches a
    multi-line write, a trailing newline, or any character that
    changed on the way to disk."""
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    try:
        back = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise SystemExit("verify: entry.txt is not valid UTF-8")
    if back != ENTRY:
        raise SystemExit(
            "verify: entry.txt does not match ENTRY "
            "(%d bytes on disk, %d expected)" % (len(raw), len(ENTRY.encode("utf-8")))
        )
    if back.endswith("\n") or back.endswith("\r"):
        raise SystemExit("verify: entry.txt has a trailing newline")
    if "\n" in back or "\r" in back:
        raise SystemExit("verify: entry.txt is not a single line")
    print("verified: read back %d chars, byte-identical to ENTRY" % len(back))


def main() -> None:
    gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), OUTPUT_PATH))
    verify_output()


if __name__ == "__main__":
    main()
