[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/Rkasyz/makefun-deadline-excuse-231/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/Rkasyz/makefun-deadline-excuse-231/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

# The Funniest Deadline Excuse

Entry for the make.fun competition
`u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9`.

## The entry

> I finished it yesterday, but my past self forgot to tell present me,
> and present me is furious at both of us.

The joke: the work is done, the deadline is still missed, and the
blame lands on a version of yourself that no longer exists to defend
itself. Present-you is angry at past-you, past-you never passed the
message on, and somehow both of them are at fault — a time-travel
stand-off with no winner, only a late delivery.

## What it does

`main.py` (Python 3, standard library only) writes the excuse — one
line, 109 characters — plus a trailing newline to `/output/entry.txt`.
It guards the gate before writing: the entry must be 1–120 characters,
a single line, and free of leading or trailing whitespace, then it
reads the file back to confirm exactly what was written.

## Run

```sh
python3 main.py
```

Deterministic: every run writes the same bytes to `/output/entry.txt`.

## License

MIT — see `LICENSE`.
