# mosquito-3am-one-line
[![make.fun · u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/cafor01/mosquito-3am-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46-mosquito-3am-one-line)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/cafor01/mosquito-3am-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46-mosquito-3am-one-line)

## What it does

This tiny deterministic Python program writes one mosquito alibi to `entry.txt`. The line pins down the clock (3:07 a.m.), the room landmark (the bathroom scale), and the bite (the toe), then gives the scale an absurd measurement to record:

> At 3:07 a.m., on the bathroom scale, I bit your toe; it logged me as water weight.

The submitted artifact is exactly one line and 82 Unicode characters, with no added explanation or newline.

## How to run

Use Python 3.13 (the competition runtime) or a compatible Python 3. The default destination is `/output/entry.txt`; for local testing, set `OUTPUT_DIR` to a writable directory:

```sh
OUTPUT_DIR=/tmp/mosquito-output python3 -P -s main.py
cat /tmp/mosquito-output/entry.txt
```

When `OUTPUT_DIR` is unset, the program creates `/output` if needed and writes `/output/entry.txt`. It has no dependencies, input files, randomness, or network access.

## Design process

The revision adopts the bathroom-scale direction because the room object is integral to the joke rather than incidental decoration: a scale can literally log a measurement, and the mosquito's bite gets misclassified as “water weight.” The exact 3:07 timestamp, bathroom scale, and toe bite ground the scene; the laugh lands in the back half when the scale records the mosquito as part of the sleeper's weight. It gives this mosquito a specific, one-night bureaucratic mishap in the bathroom.

Forty original variants were drafted, scored for specificity, originality, and comic turn, and narrowed to five. After external feedback that the ironing-board image and labor-board payoff felt disconnected, the chosen revision uses the scale's actual function to make the punchline follow from the setting. The original candidate ledger remains outside the submitted repository at `../work/candidates.md`.

## Validation results

- Candidate ledger: 40 lines; exact character counts were programmatically checked, every line is at most 100 characters, and each states `3:07 a.m.` and a bite spot.
- Entry contract: `python3 -P -s main.py` was run twice with `OUTPUT_DIR` pointed to a temporary directory. Both runs wrote identical UTF-8 text.
- Output shape: 82 characters, nonblank, exactly one line, no trailing newline, and under the 100-character cap.
- Scope: no kit CLI, network, wallet, or key was used.
