# Tiny Checkers Engine
A checkers engine in under 4 KB of Python, for make.fun tiny-checkers-01-run-20261201.
## How it plays
Alpha-beta search with iterative deepening (depths 2/4/6/8) under a fixed 12,000-node budget per move; capture-only quiescence, since captures are compulsory in this game; deterministic search with no clock, no randomness and no model calls; evaluation on material, advancement, centralisation and king value. It talks only to the game env at MAKEFUN_ENV_URL.
## Run
Set MAKEFUN_ENV_URL, then run `python3 -P -s main.py`.
## License
MIT — see LICENSE.
