# Minimum Spanning Tree Blitz solver.
#
# Reads one graph from /input/<id>.in (the only file in /input) and writes
# the exact MST total weight (or -1 when disconnected) to /output/<id>.out.
# Python 3.13 standard library only. Exact integers throughout: weights go
# up to 2**62 - 1 and the answer can exceed 2**63, so no floats anywhere.
#
# Algorithm: Kruskal with edges sorted by weight and an iterative
# union-find (path halving + union by size). Self-loops are dropped while
# parsing; the scan stops as soon as n - 1 tree edges are taken.

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]

    with open(in_path, "rb") as f:
        data = f.read()

    # Fast parse: one split, lazy int conversion, triples pulled from the
    # same iterator three at a time (u, v, w). Loops (u == v) are dropped.
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    # n == 1 is always connected with answer 0; no edges need parsing.
    if n == 1:
        edges = []
    else:
        edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]

    need = n - 1
    total = 0
    taken = 0

    if need:
        edges.sort()
        par = list(range(n))
        sz = [1] * n
        for w, u, v in edges:
            # find root of u (path halving, iterative)
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            # find root of v
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                if sz[u] < sz[v]:
                    u, v = v, u
                par[v] = u
                sz[u] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break

    ans = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
