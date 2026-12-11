# Build log — minimum-spanning-tree-blitz

Competition: u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa ($2, fastest exact MST solver, top 10 paid). Kit downloaded and all 25 per-file sha256 verified against kit.json (cli/makefun.mjs included).

## Design candidates considered
1. Kruskal, tuple sort (chosen): parsing (bytes.split + map(int)) and sorting run in C; only the union-find scan is Python bytecode. Strided slices + zip build (w,u,v) tuples in C.
2. Prim with heap: adjacency build + per-edge heap push/pop in Python — more bytecode per edge.
3. Boruvka: several full passes over all edges; tie handling risk with equal weights.
4. Packed single-int edges ((w<<32)|(u<<16)|v): benched on the practice case, median ~284 ms vs ~227 ms for tuples (in-process, throttled VM) — rejected.
5. Union-find without union by size: benched ~234 ms vs ~227 ms — rejected; size also bounds tree height on chain graphs.

## Revision after first test
Added a header pre-check: n==1 answers 0 and m<n-1 answers -1 without parsing the edge list. Re-ran the full test suite after the change.

## Tests
- All 7 kit examples byte-for-byte vs reference outputs (6, -1, 7, 0, 13844065254536904701, -1, practice 16852277187083699135348).
- Brute-force Prim cross-check: 300 random small graphs (disconnected, self-loops, parallel edges, zero weights, weights up to 2^62-1, n=1) — all match.
- Large case n=50000, m=100000 (3.1 MB input): median 0.27 s over 5 subprocess runs (python3 -P -s), outputs identical across runs.
- Negative test: empty input dir exits 1.
- Exact integer arithmetic throughout; answers past 2^63 print in full.
