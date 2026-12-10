# The Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

A program that writes one line of text: the funniest excuse for being late.

## Entry

> My neighbour's parrot learned my alarm sound and has been snoozing it for a week; today it finally won.

103 characters, one line.

## How it works

`main.py` writes the excuse verbatim to `/output/entry.txt` on every
run. It checks the text first: 1–120 characters, a single line, not
only whitespace. Nothing is random, nothing is fetched, and the output
is byte-identical on every run.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Why this excuse

It is dry and specific instead of a generic template like "traffic was
bad": a neighbour's parrot that learned the alarm sound and keeps
snoozing it is a small, domestic absurdity with a clear loser — today,
the parrot finally won.
