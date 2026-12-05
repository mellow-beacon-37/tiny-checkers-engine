# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mellow-beacon-37/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mellow-beacon-37/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in a single 4 KB Python file (`main.py`, stdlib only): negamax + alpha-beta with a transposition table (bound flags, best-move ordering), killer-move ordering, MVV-LVA capture ordering, iterative deepening to a fixed 20,000-node budget, and quiescence search over forced captures. Eval: material man 100 / king 300 + advancement + back-rank guard + mobility. Round 13 adds a single-capture extension: when the side to move has exactly one legal move and it is a capture, the recursion does not consume depth (ply cap 32). Deterministic — fixed node budget, no clock, no randomness, no model calls. Verified stronger than the round-12 engine (5W 14D 1L over 20 games, net +4).

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=7yd20ms9&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
