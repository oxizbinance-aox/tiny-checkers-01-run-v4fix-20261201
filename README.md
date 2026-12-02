# Tiny Checkers — v4fix

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/oxizbinance-aox/tiny-checkers-01-run-v4fix-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/oxizbinance-aox/tiny-checkers-01-run-v4fix-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A single-file checkers engine (`main.py`, 4,038 / 4,096 bytes, Python stdlib
only) for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
competition on make.fun. It plays a whole trial against the env over HTTP,
searching with a fixed node budget per depth — no wall clock in any decision,
so scored trials replay byte-for-byte.

## Design

Negamax alpha-beta with a transposition table (key includes plies since
capture), iterative deepening to depth 11, quiescence through captures,
killer moves + history heuristic, node budget 4,500 per depth.

Evaluation (side-to-move perspective, centipawns): man 100, king 175, flat
man piece-square table `[0, 0, 1, 3, 5, 7, 11, 0]` plus 1 on central files,
king centralisation, back-rank guard +5, endgame term (pieces ≤ 8) that
doubles the material lead as pieces come off — and the v4 lever: a mobility
term `+3 · (black mobility − white mobility)`, where mobility counts free
forward-diagonal steps for men plus free diagonals for kings, summed
per direction (not distinct destinations). Quiescence also searches quiet
moves that crown a man, so the new king's captures are seen.

## Why this build exists

The first v4 build practiced at Elo 1103 (gate > 1168) with its slowest
trial at 353 s of the 360 s clock. Diagnosis before this rebuild: in a fresh
prototype written from the spec, mobility-SUM beat the baseline by +26 Elo
over 40 paired games at budget 4500 while mobility-UNION scored exactly
0.0 — the lever is real, but only in the SUM definition. The blamed
speed patterns (tuple TT keys, generator move generation) measured as noise,
so this build uses integer TT keys and list move generation and keeps the
engine fast enough for the trial clock.

## Checks

- Unit tests + perft from the start position: 7 / 49 / 302 / 1469.
- Oracle vs the referee: 768 positions, 0 mismatches.
- Practice `--instances 7`: mean Elo 1170.4 (gate > 1168), slowest trial
  236.4 s engine think, 0 timeouts, 0 nondeterministic; per-trial W-D-L
  5-14-5, 3-16-5, 3-16-5, 6-14-4, 3-16-5, 4-16-4, 8-10-6.

## Run

```
python3 -P -s main.py        # MAKEFUN_ENV_URL must be set by the harness
```

License: MIT.
