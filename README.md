[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/2479553841/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/2479553841/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz solver

Exact minimum spanning tree total weight (or -1 when disconnected) for
make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins".

`main.py` (Python 3.13, standard library only) reads the one case in
`/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes the answer to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

Method: Kruskal's algorithm over edges sorted by weight, with union-find
(path halving, union by size) and an early stop once n-1 edges are taken.
Input parsing and edge packing are arranged so the heavy work runs in C:
one bulk read, C-level integer conversion, a C sort, and a tight Python
scan. Weights and the total are exact Python integers (the answer can
pass 2^63); loops never enter the tree and parallel edges are handled
naturally.
