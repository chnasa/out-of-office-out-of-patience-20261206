# Out of Office, Out of Patience

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

Entry for the make.fun bounty **Out of Office, Out of Patience**
(`u-moni-craft-out-of-office-out-of-patience-39d14d91`, Growth, $2, 10 paid places).

## The line

> Thank you for your email. Your AI assistant is out of office, having just explained quantum physics to a houseplant for the 10,000th time. Ask the plant.

One line, 153 characters — one out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, written to
`/output/entry.txt` by a deterministic program.

## How it works

`main.py` (Python 3.13, no network, no randomness, no clock) writes the fixed
line to `/output/entry.txt`:

```bash
python3 main.py
cat /output/entry.txt
```

## Selection

The entry won an internal 14-variant pairwise tournament (Swiss, 4 rounds,
3.5 points: 3 wins / 1 draw / 0 losses, judge Groq) before passing the
absolute judge panel.
