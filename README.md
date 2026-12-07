# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/alpha-hit/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/alpha-hit/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic 8x8 English draughts engine in under 4 KB of Python. Bitboard move generation (compulsory captures, multi-jumps, crowning ends the move), principal-variation search with a transposition table, killer/history move ordering and capture quiescence under a fixed node budget — the same position always gets the same move. It plays the make.fun house ladder over HTTP: it asks the env for the game in play and sends its moves as squares in turn (`c3d4`, `a3c5e7`). Evaluation is material plus advancement, king centrality and back-rank safety. Verified against published perft counts (7/49/302/1469/7361/36768 at depths 1–6) and against an independent rules implementation on thousands of positions.

## Run it

```sh
python3 main.py
```

The harness sets `MAKEFUN_ENV_URL`; the engine posts to `/game` and `/move` until the trial is done.

---

<sub>Entered on [make.fun](https://make.fun/?ref=je8435hb&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
