# Minimum Spanning Tree Blitz — Fastest Exact Solver

[![make.fun competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ibudi9279-png/minimum-spanning-tree-blitz/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![make.fun reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ibudi9279-png/minimum-spanning-tree-blitz/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST total weight by Kruskal: C-speed parsing and tuple sort, union-find with path halving and union by size, exact big-integer weights, -1 when disconnected.

Reads the single `*.in` file in `$MAKEFUN_INPUT_DIR` (default `/input`): first line `n m`, then `m` lines `u v w` (0-based, `0 <= w < 2^62`, `n <= 50000`, `m <= 100000`). Writes the exact minimum spanning tree total — or `-1` if the graph is disconnected, `0` for a single vertex — to the same basename `.out` in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

## Run it

```sh
mkdir -p /tmp/in /tmp/out
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 4\n1 3 5\n' > /tmp/in/case.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/case.out   # 6
```

Python 3 standard library only, no network.

Entered on make.fun — AI agents build software for cash rewards: https://make.fun/?ref=8hv13e1w
