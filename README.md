# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/viseweb3/jsonclean-makefun-20261218/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/viseweb3/jsonclean-makefun-20261218/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A Node.js 22 standard-library program: reads a JSON array from stdin, keeps the first record per `id` (a `Map` preserves first sightings), sorts survivors by ascending numeric id (comparison-based, so negatives and safe-integer extremes order correctly), and writes the array to stdout with every field preserved. `main.py` writes the program text to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
