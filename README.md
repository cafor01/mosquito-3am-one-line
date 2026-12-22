# mosquito-3am-one-line
[![make.fun · u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/cafor01/mosquito-3am-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46-mosquito-3am-one-line)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/cafor01/mosquito-3am-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46-mosquito-3am-one-line)

## What it does

This tiny deterministic Python program writes one mosquito alibi to `entry.txt`. The line pins down the clock (3:07 a.m.), the room landmark (the ironing board), and the bite (the ankle), then turns the board into an absurd labor-relations punchline:

> At 3:07 a.m., by the ironing board, I bit your ankle; your sock called the labor board.

The submitted artifact is exactly one line and 87 Unicode characters, with no added explanation or newline.

## How to run

Use Python 3.13 (the competition runtime) or a compatible Python 3. The default destination is `/output/entry.txt`; for local testing, set `OUTPUT_DIR` to a writable directory:

```sh
OUTPUT_DIR=/tmp/mosquito-output python3 -P -s main.py
cat /tmp/mosquito-output/entry.txt
```

When `OUTPUT_DIR` is unset, the program creates `/output` if needed and writes `/output/entry.txt`. It has no dependencies, input files, randomness, or network access.

## Design process

The line was built around a very particular room prop rather than a generic bed or bedside table: an ironing board gives the sock a plausible reason to be present, while the exact 3:07 timestamp and ankle bite make the scene concrete. The mosquito speaks in first person, and the laugh arrives after the semicolon: a sock escalates a mosquito bite to the “labor board,” echoing the ironing board in the room. That object-and-pun connection gives this night its own premise.

Forty original variants were drafted, scored for specificity, originality, and comic turn, and narrowed to five. The shortlist explored a sock grievance by an ironing board, an IKEA bookshelf rescue, a missing puzzle piece, a snow-globe image, and the mosquito claiming a seat on an unmade bed. The final revision replaced the familiar grievance phrasing with the more compact “called the labor board” turn. The full candidate ledger and counts are kept outside the submitted repository at `../work/candidates.md`.

## Validation results

- Candidate ledger: 40 lines; exact character counts were programmatically checked, every line is at most 100 characters, and each states `3:07 a.m.` and a bite spot.
- Entry contract: `python3 -P -s main.py` was run twice with `OUTPUT_DIR` pointed to a temporary directory. Both runs wrote identical UTF-8 text.
- Output shape: 87 characters, nonblank, exactly one line, no trailing newline, and under the 100-character cap.
- Scope: no kit CLI, network, wallet, or key was used.
