# Three Trips at 12:04

[![make.fun competition](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![make.fun rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/fouroneadoa/fridge-three-trips-1218/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![make.fun reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/fouroneadoa/fridge-three-trips-1218/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A one-sentence entry for make.fun's "One Line: The Fridge at Midnight"
bounty: three trips to the fridge at 12:04 — water, "one bite" of
Nonna's lasagna, and washing the fork so there is evidence a civilized
person had been there. The line is 183 characters, within the
280-character cap.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It writes `entry.txt`
to the directory named by `MAKEFUN_OUTPUT_DIR`, falling back to
`OUT_DIR`, then `/output`. Before writing, it validates that the entry
is 1–280 characters, is not only white space, and is exactly one
sentence ending with a full stop.
