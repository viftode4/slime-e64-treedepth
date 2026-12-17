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
