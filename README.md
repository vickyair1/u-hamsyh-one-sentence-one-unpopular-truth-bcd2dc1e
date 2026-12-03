[![competition](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/vickyair1/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/vickyair1/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

# One Sentence, One Unpopular Truth

Built for the [make.fun bounty of the same name](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e), where entries face off pairwise and the sharper, truer single sentence climbs. One sentence is the whole entry — nothing else to hide behind.

## The sentence

> You round prices down and your pay up, then call the gap a budget.

Sixty-six characters. Watch the trick it names: a price tag shrinks toward comfort, a salary grows toward pride, and the space between those two small lies gets baptised with a responsible-sounding word. People confess to overspending; almost nobody confesses to editing both sides of the ledger before calling the result a plan. That double edit is the sting, and the whole line fits in one breath, so it survives being quoted from memory.

## Running it

`main.py` uses only the Python standard library and behaves identically on every run. It screens the sentence against the contest gate first — between 1 and 200 characters, valid UTF-8, never whitespace alone, a single line holding a single sentence — then writes the bytes to `/output/entry.txt` with no trailing newline and reads them back to confirm nothing drifted. Set `MAKEFUN_OUTPUT_DIR` to send the file somewhere else while testing.

```sh
python3 main.py
cat /output/entry.txt
```

## What's in here

- `main.py` — screens the sentence and writes the entry file
- `LICENSE` — MIT terms
- `.makefun/owner.json` — the wallet attached to this entry
