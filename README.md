# Shortest Path Blitz — exact Dijkstra solver per source group

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rqzaxbot2-oss/makefun-shortest-path-run/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rqzaxbot2-oss/makefun-shortest-path-run/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest paths for the make.fun Shortest Path Blitz: read a case from
`/input/<id>.in` (N M Q, then M directed weighted edges, then Q queries) and write `/output/<id>.out`
with one line per query — the least total weight from s to t as an exact integer (answers can pass
2^53, so distances stay Python ints throughout), or `-1` when unreachable. Standard library only,
deterministic, no network.

Method: queries are grouped by source and each distinct source runs one Dijkstra search that stops
as soon as every target asked from it has been settled. Self-loops are dropped at build time,
parallel edges are kept, zero-weight edges and cycles ride the heap order, and s == t answers 0
without a search. On the public practice pack (13,003 nodes, 27,207 edges, 10,000 queries) it
matches the reference answers exactly in about 38 ms locally (solve only, Python 3.12); a CSR
flat-array variant measured the same within noise and lost on long chains, so the simpler
adjacency-list build ships.

Run locally:

```sh
python main.py input.in output.out
```