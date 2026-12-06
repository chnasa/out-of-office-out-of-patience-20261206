#!/usr/bin/env python3
"""Out of Office, Out of Patience — deterministic one-line entry.

Writes the tournament-winning one-line out-of-office auto-reply to
/output/entry.txt. Fully deterministic: fixed text, no clock, no random,
no I/O besides the single output write.
"""

import os

TEXT = (
    "Thank you for your email. Your AI assistant is out of office, having "
    "just explained quantum physics to a houseplant for the 10,000th time. "
    "Ask the plant."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
