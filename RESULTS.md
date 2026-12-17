# Results (gc66-palomar / SLIME, 17 Dec 2026)
Question: does a graph with minimum degree 3 and no cycle of length 4, 8, 16, 32 (so none of length 2^k) exist inside elimination trees of height t (tree-depth <= t) with at most b children per node? Solver: td_sat2.py (CaDiCaL, lazy blocking of found cycles).

| height t | b | result | run |
|---|---|---|---|
| 5 | 3, 4, 6 (C4 only) | UNSAT | local |
| 6 | 3, 4 | UNSAT | local |
| 6 | 5, 6 | UNSAT, 4 seeds each | Actions 50032368398 |
| 6 | 7 | UNSAT, 617 iterations | Actions 50061163562 |
| 6 | 8, 10 | killed, out of memory, no result | Actions 50060404738, 50061163562 |
| 7 | 3, 4 | pending | Actions 50032368398 |

Not a proof for tree-depth 6: a minimal counterexample may need more children per node than b. Control: with C8 allowed the same encoding returns the Petersen graph.
Made by SLIME

## Sound template, height 6 (17 Dec 2026, run 50095257819)
td_sat3.py: rooted template of height 6 where a depth-d vertex has at most 3d children and a depth-5 vertex at most 2 leaf children (6016 vertices; no free branching parameter). Forbidden cycle lengths 4, 8, 16, 32 (a cycle of length n has tree-depth 1+ceil(log2 n), so tree-depth <=6 means n <= 32).
- sound: UNSAT after 4377 rounds, 3278 s. So no graph of tree-depth <=6 with minimum degree >=3 avoids C4, C8, C16 and C32, if the two bounds hold. The bounds are argued in td_lemmas.md (below) and are not yet independently reviewed.
- control (C8 allowed): returns a 401-vertex graph, min degree 3, no C4.
- height 7 (run 50032368398, b=3 and b=4, 4 seeds): no verdict after 19,500 s.
Recheck: pip install python-sat; LAZYC4=1 python td_sat3.py 6 2 4,8,16,32

### Calibration (run 50116342845)
Same template, only C4 forbidden, vertex cap: cap 9 UNSAT (245 rounds); cap 10 returns a cubic graph on 10 vertices with no C4. Matches the known minimum order 10 for a C4-free graph of minimum degree 3 (from memory of the extremal numbers, not checked with geng). Not yet done: a DRAT proof of the sound UNSAT.

## Independent check of the calibration minimum (17 Dec 19:15 UTC)
`python3 cubic_c4free_min.py`: exhaustive backtracking finds cubic C4-free graphs on 10 and 12 vertices and none on 4, 6 or 8. This matches the order-10 minimum the SAT encoding gave at cap 10.

## DRAT-checked (17 Dec 19:50 UTC, run6 = Actions run 50137152109)
Height <= 6, sound template: the final CNF (146,059 variables, 1,611,856 clauses incl. lazy C4 clauses) is UNSAT, kissat DRAT proof, `drat-trim: s VERIFIED`. Artifacts cnf6/ (final.cnf.gz + sha256, sound.txt) and proof6/ (kissat.txt, dratcheck.txt). Solve times over three runs: 3278, 5891, 1274 s, all UNSAT.
Recheck: download the artifacts, `zcat final.cnf.gz > f.cnf`, check sha256, run `kissat f.cnf proof.drat` then `drat-trim f.cnf proof.drat`.
Not covered by the proof: that each lazy clause follows from the encoding (audit pending), and lemmas L1, L2 in td_lemmas.md.

## Lazy-clause audit (17 Dec 20:00 UTC)
`audit_lazy.py td_sat3.py final.cnf` (needs python-sat): the first 270,603 clauses of the run6 CNF equal the regenerated base encoding; the other 1,341,253 are each a single forbidden simple cycle of template edges, of length 4 (544,178), 8 (619,309) or 16 (177,766). 0 failures. Remaining on reasoning only: lemmas L1, L2 (td_lemmas.md) and the encoding's meaning.
