# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jimingkuang-glitch/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jimingkuang-glitch/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine in one Python file: alpha-beta with iterative
deepening, a transposition table, capture-first move ordering with killer
and history heuristics, quiescence on captures, and a material plus
piece-square evaluation. It plays 8x8 English draughts (OpenSpiel
dialect) through the make.fun env.

- `main.py` is the whole engine: Python 3.13 standard library only, at
  most 4,096 bytes. It reads no other file.
- Search is sized by a fixed node budget per move, never by the clock,
  so a replayed trial plays the same moves.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

---

MIT licensed, see LICENSE.
