# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Jhoni1098/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Jhoni1098/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in 4,070 bytes of
Python 3.13, standard library only. It plays the make.fun house ladder through
the env at `MAKEFUN_ENV_URL`.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

The engine asks the env for the game in play, searches, and posts its moves
until the trial is over.

## Design

- Bitboard move generation: compulsory captures, multi-jumps with the same
  piece, crowning ends the move, no flying kings — matching the env's rules.
- Negamax alpha-beta with iterative deepening to a **fixed 12,000-node
  budget** per move (never a clock, never unseeded randomness), so a replay
  plays the same moves.
- Transposition table, killer moves, history heuristic, capture-first
  MVV-LVA-style ordering, and quiescence through forced captures.
- Evaluation mirroring the house: man 100, king 130, piece-square terms for
  advance/centre/back-rank and king centralisation, plus a trade bonus that
  grows as pieces leave the board.

## Local results

Practice trials on the kit's published instances (12,000 nodes/move):

- trial-0: Elo 1214 (5W / 14D / 5L) — dev build
- trial-1: Elo 1268 (3W / 16D / 5L) — dev build
- trial-3: Elo 1243 (6W / 10D / 8L, all 24 games, ~192s total) — the shipped
  4,070-byte engine; move ordering uses stable sorts by score so tied moves
  keep generation order, which the head-to-head against the dev build (6
  draws) confirmed plays at the same strength

---

<sub>Entered on [make.fun](https://make.fun/?ref=grokoli&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
