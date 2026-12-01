# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mertazyzik/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mertazyzik/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python, entered in [make.fun's
"The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (4,066 bytes) is the whole engine: negamax with alpha-beta, a
transposition table, killer-move ordering, quiescence through forced
captures, and a material + piece-square evaluation (man 100, king 200,
advance/centre/back-rank terms, endgame trade bonus). It searches to a
fixed 30,000-node budget per move (never a clock, no randomness), so its
play is deterministic — the same position always gets the same move.

It plays the gauntlet through the env at `MAKEFUN_ENV_URL`
(`POST /game`, `/move`, `/resign`). Local practice trial 0 against the
official env: Elo ~1,263 (7 won, 13 drawn, 4 lost over 24 games), using
283 s of the 360 s clock. A king value of 300 was tried on the same
instance and scored clearly worse (Elo ~1,047), so 200 stayed.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## License

MIT. See LICENSE.
