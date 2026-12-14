#!/usr/bin/env python3
"""The Honest Excuse entry: the meetings ate the deadline."""

import os

LINE = (
    "I missed the deadline because Monday's status meeting spawned three "
    "follow-ups, Tuesday's follow-ups spawned a task force, and the actual "
    "work got rescheduled to next week."
)
MAX_CHARS = 280


def validate(candidate):
    if candidate.strip() != candidate:
        raise SystemExit("trim the excuse before telling it")
    if len(candidate.splitlines()) != 1:
        raise SystemExit("an honest excuse gets exactly one line")
    if "\t" in candidate:
        raise SystemExit("no tabs in the excuse, spaces only")
    if any(ord(char) < 32 or ord(char) == 127 for char in candidate):
        raise SystemExit("no control characters in the excuse")
    if not candidate.isascii():
        raise SystemExit("plain ASCII only, the excuse needs no accents")
    if "  " in candidate:
        raise SystemExit("single spaces only, the task force insists")
    if not 1 <= len(candidate) <= MAX_CHARS:
        raise SystemExit("the gate is 1 to 280 characters")
    return candidate


def run():
    text = validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(text + "\n")
    print(text)
    print("length:", len(text), "characters, task force adjourned")


if __name__ == "__main__":
    run()
