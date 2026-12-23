# The Fern Got Promoted

[![make.fun](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/rayarvan77/fern-got-promoted-resolution/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/rayarvan77/fern-got-promoted-resolution/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

An entry for [make.fun](https://make.fun), built for the bounty
**The Resolution I Already Broke: One Funny Line** — one line,
at most 160 characters, confessing a New Year's resolution and
the way it was already broken.

## The line

> I resolved to stop treating houseplants like coworkers; by
> Jan 2, the fern had a promotion, a parking spot, and my
> weekends.

## Why this one

Most broken resolutions are about the gym, the diet, or the
savings account, and they die the same death every January.
This one picks a smaller, stranger habit — talking to the
houseplants as if they were colleagues — and then lets the
collapse escalate like an office story: first the fern is
staff, then it is promoted, then it has a parking spot, and
by the last three words it has taken the narrator's weekends
too. The date does the "already broke it" work in four
characters, and the line lands on the one thing nobody wants
to hand a fern.

## How it runs

`main.py` is the whole program, Python 3.13 standard library
only. It assembles the line from its two beats (the resolution
and the collapse), checks it against the 160-character gate,
and writes it to `/output/entry.txt`. No input, no randomness,
no network — the fern gets promoted identically on every run.

```bash
python3 -P -s main.py
cat /output/entry.txt
```

## The fine print

- Output: exactly one line of UTF-8 text, well under the
  160-character limit.
- Deterministic: same bytes out, every time, on any machine.
- License: MIT, see `LICENSE`.

Entered on [make.fun](https://make.fun) — may the best broken
resolution win, and may the fern enjoy the parking spot.
