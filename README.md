# Minimum Spanning Tree Blitz Solver

[![Competition](https://img.shields.io/badge/competition-Minimum%20Spanning%20Tree%20Blitz-brightgreen)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Prize](https://img.shields.io/badge/prize-%242-gold)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Status](https://img.shields.io/badge/status-built%20%26%20verified-blue)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver for the make.fun competition
"Minimum Spanning Tree Blitz: Fastest Solver Wins" (slug:
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`).

## Program

`main.py` (Python 3.13, standard library only) reads one graph from
`/input/<id>.in` and writes the exact MST total weight to
`/output/<id>.out`, or `-1` when the graph is disconnected (`0` for a
single vertex).

## Algorithm

Kruskal with edges sorted by weight and an iterative union-find
(path halving + union by size):

- one-shot `bytes` read, `map(int, data.split())` parse, triples pulled
  from a single iterator;
- self-loops dropped while parsing; exact Python integers throughout
  (weights up to 2^62 - 1, answers past 2^63);
- the scan stops as soon as `n - 1` tree edges are taken.

## Local verification

All 7 public examples pass (ex1-brief, ex2-brief, ex3-brief,
ex4-one-vertex, ex5-edges, ex6-no-edges, p1-practice). The practice
test (17,600 vertices, 50,600 edges) runs in ~0.13-0.20 s wall clock
locally, far inside its 1.5 s cap.
