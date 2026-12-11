# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/k1439/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/k1439/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty, $2 USDC. Python 3.13, standard library only.

## Run it

```sh
python3 main.py
```

The grader runs it once per test: it reads the graph from `/input/<id>.in` and writes the answer to `/output/<id>.out`. To run it by hand on a local case, point it at your own directories:

```sh
MST_INPUT_DIR=./input MST_OUTPUT_DIR=./output python3 main.py
```

## Method

Kruskal's algorithm, tuned for low constant factors:

- the whole input is parsed in one pass with `map(int, data.split())`;
- edges are grouped straight from the parsed integers, with no per-edge loop and no copied slices, then sorted once by weight;
- a union-find structure with path halving and union by size scans the sorted edges until `n - 1` are taken;
- a graph with fewer than `n - 1` edges is answered `-1` without sorting, and a single-vertex graph is answered `0`.

Weights are exact integers throughout, so totals past 2^63 are written in full. Loops and repeated edges need no special case: a loop joins a vertex to itself and is skipped by the union-find test, and of repeated edges only the lightest one joining two different components is ever taken.
