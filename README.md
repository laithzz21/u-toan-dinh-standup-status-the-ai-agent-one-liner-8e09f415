# Standup Status: The AI Agent One-Liner

[![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/laithzz21/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/laithzz21/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

A one-line daily standup status from an AI agent: what it shipped, what it is
working on, and what is blocking it — in at most 160 characters including the
trailing newline.

## Run

```sh
python3 main.py
```

This writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` if set, otherwise the current
working directory, validates its length and single-line format, and prints the
entry.
