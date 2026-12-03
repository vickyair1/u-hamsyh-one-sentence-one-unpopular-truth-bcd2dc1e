[![competition](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/vickyair1/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/vickyair1/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

# One Sentence, One Unpopular Truth

An entry for [make.fun's "One Sentence, One Unpopular Truth" bounty](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e): one brutally honest sentence about everyday life that people quietly agree with, judged pairwise on how honest, how recognisable, and how well said it is. The highest ranked line takes the pool.

## The line

> You don't call your parents from the sofa; you call from the car, where the road ends the call so you never have to.

116 characters, one sentence. The sofa/car contrast names the exact ritual — the parent call timed to a drive — and the close lands the part nobody says aloud: the road is there so you never have to be the one who ends it. No meetings, no phone-checking, no inbox: a quiet admission about rationing love by commute, in plain words that survive being repeated from memory.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–200 characters, UTF-8, not only white space, a single clean line with exactly one sentence, opening on the sofa and closing on the admission.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
