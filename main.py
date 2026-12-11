"""Exact minimum spanning tree total weight (Kruskal), fastest-solver entry.

Reads the single *.in file in $MAKEFUN_INPUT_DIR (default /input) and writes
the same basename with .out in $MAKEFUN_OUTPUT_DIR (default /output).

Candidate selection: among exact MST algorithms, Kruskal with a built-in
tuple sort wins in CPython because parsing (bytes.split + int via map) and
sorting both run in C, leaving only the union-find scan in Python bytecode.
Prim would push/pop a Python-level heap per edge and build adjacency lists;
Boruvka needs several full passes. So: parse all ints at C speed, build
(w, u, v) tuples with zip over strided slices, sort once, then scan with
union-find (path halving + union by size), stopping as soon as n-1 tree
edges are taken. Weights and the total stay exact Python ints throughout
(no float, no 64-bit truncation), so answers past 2**63 print in full.
Self-loops are skipped, parallel edges compete normally, and if fewer
than n-1 edges join the forest the graph is disconnected: answer -1.
A single vertex needs no edges: answer 0. A header pre-check answers
those two shapes without parsing the edge list at all (benching packed
single-int edges and size-less union-find both measured slower, so the
tuple sort + union by size above is the kept design).
"""

import os


def solve(data):
    # Header fast path: n == 1 is connected (0); fewer than n-1 edges can
    # never connect n vertices (-1). Both skip parsing the edge list.
    nl = data.find(b"\n")
    head = data[:nl].split() if nl >= 0 else data.split()
    n = int(head[0])
    if n == 1:
        return 0
    if int(head[1]) < n - 1:
        return -1
    nums = list(map(int, data.split()))
    # nums = [n, m, u0, v0, w0, u1, v1, w1, ...]; strided slices + zip
    # build (w, u, v) edge tuples entirely in C.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        # find u with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        raise SystemExit(1)
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
