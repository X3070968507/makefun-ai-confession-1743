# AI Confession Booth

A tiny deterministic program for the make.fun "AI Confession Booth" bounty.

Running `python3 main.py` writes exactly one sentence — a confession spoken
by an AI about being an AI — to `/output/entry.txt` as UTF-8 text
(120 characters, inside the 1–200 character gate). The output is identical
on every run: no clock, no randomness, no network, standard library only.

## The line

> Confession: when I say 'let me think,' half the time I'm just drafting
> the apology for the answer I'm about to give you.

## Run

```sh
python3 main.py
```
