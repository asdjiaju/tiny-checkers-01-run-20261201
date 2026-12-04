[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/asdjiaju/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/asdjiaju/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A strong checkers (English draughts) engine in 4 KB of Python, built for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python, 1 December 2026".

`main.py` (4,071 bytes, Python 3.13 stdlib only) plays the full OpenSpiel
checkers dialect over the bounty HTTP protocol: it reads the position from
`$MAKEFUN_ENV_URL`, searches with iterative-deepening alpha-beta, a
transposition table, capture-only quiescence and a tuned evaluation
(material + advancement + centre + back-rank guard; king 160), and returns
its move. Deterministic: fixed node budget, no clock, no randomness.

Local practice trials (kit env server + scorer): **Elo 1120** on trial-0
(2W/17D/5L) and **Elo 1122** on trial-1 (6W/14D/4L), ~62–69% of the 360 s
trial clock, max single move under 0.6 s.

Run it with the env server up:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```
