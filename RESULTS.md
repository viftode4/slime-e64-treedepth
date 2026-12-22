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

## Height 7 (20 Dec 2026, Actions run 50549747535, workflow run17.yml)
td_sat7.py with LEX=1 DEG4=1, args `7 3 4,8,16,32,64`, fresh pool, 3 seeds, 8000 s each. Seed 1 UNSAT (12,100 iterations, 5,973 s), seed 2 UNSAT (12,114 iterations, 7,215 s), seed 3 no verdict. Final CNFs (199,330 variables; 3,704,251 and 3,720,295 clauses): kissat UNSAT, `drat-trim: s VERIFIED` on both. audit_lazy7.py on both: base prefix identical, every lazy clause a simple template cycle of length 4, 8, 16 or 32, 0 failures. Statement and proof outline: WRITEUP7.md. Not covered by the DRAT proof: the lemmas, LEX and DEG4 (paper arguments; a separate reader found no hole).
Made by SLIME
Control at t=7 (20 Dec 03:50 UTC, same td_sat7.py with LEX=1 DEG4=1, only C4 forbidden): returns a cubic graph on 18 vertices, 27 edges, no 4-cycle (checked separately: all degrees 3, no pair of vertices with two common neighbours). So the height-7 encoding with symmetry breaking and edge-minimality is not empty by construction. The control with C8 allowed (forbid 4,16,32,64) was killed by its 1500 s timeout with no verdict (run too slow locally), so it says nothing either way.
Made by SLIME

## 20 Dec, after run 50549747535
- A local re-run of seed 2 (my own kissat + drat-trim on a second machine) was stopped at 90 min, proof 313 MB and growing 1 MB/min, on a full disk. It would only repeat what drat-trim already reported as VERIFIED on the Actions runner. The two Actions verifications (seeds 1, 2) stand; the local copy is not claimed.
- t=8 is not a parameter change: `python td_sat7.py 8 3 4,8,16,32,64` prints `lex aux 1545864` (t=7 is about 58k-scale) and dies with std::bad_alloc under a 3 GB limit before the first SAT call. A t=8 attempt needs a smaller lex encoding, not more runner time.

## SAT Modulo Symmetries: no counterexample on 32 or fewer vertices (22 Dec 2026)
Question: is there a graph on n <= 32 vertices with minimum degree 3 and no cycle of length 2^k? Solver: SAT Modulo Symmetries (markirch/sat-modulo-symmetries, glasgow forbidden-subgraph checker) via sms_lemma.py (C4 in the encoding, longer lengths in forb.txt; for n <= 31 only C4, C8, C16 can occur, for n = 32 also C32). Edge lemma: no edge joins two vertices of degree >= 4 (deleting it keeps minimum degree 3 and creates no cycle; a minimal counterexample can be assumed edge-minimal). Smaller connected components also have minimum degree 3, so a counterexample on at most 32 vertices gives one on exactly some n <= 32; every n from 4 to 32 was run.

| n | forbidden | method | result | time | run |
|---|---|---|---|---|---|
| 4-23 | C4, C8, C16 | plain, lemma | UNSAT (every n) | 0.03 s - 46 s | 51078939239 (sms8; the n=18 job hung while building and was re-run, 1.0 s) |
| 22, 24, 25, 26 | C4, C8, C16 | plain, lemma | UNSAT | 14 s, 72 s, 206 s, 298 s | 50628582295 (sms3) |
| 27, 28, 29 | C4, C8, C16 | plain, lemma | UNSAT | 18.6 min, 107 min, 102 min | 50629199200 (sms4) |
| 30 | C4, C8, C16 | cube and conquer, 12290 cubes, 16 parts | UNSAT, every cube 0 graphs | longest part 34 min | 50632434022 (cc) |
| 31 | C4, C8, C16 | 19024 cubes, 16 parts | UNSAT | longest part 64 min | 50633106616 (cc) |
| 32 | C4, C8, C16, C32 | 24836 cubes, 16 parts | UNSAT | longest part 181 min | 50633144664 (cc) |

Controls (the setup is not empty by construction): n = 14..22 with {C4, C8} forbidden is UNSAT and n = 24 {C4, C8} returns 4 graphs, as in arXiv 2609.04686 (minimum 24); with the lemma n = 24 {C8} still returns the same 4 graphs (67 s instead of 777 s); the same 4 graphs come out through all 4566 cubes at n = 24, so the cubing loses nothing there. Cube counts: each part's solve.txt has one "Number of graphs" line per cube, sum over parts = 12290, 19024, 24836 = lines in cubes.txt; the last count of every part is 0.
Not covered: no DRAT proof from SMS (the earlier tree-depth results have DRAT); the lemma and the cube generator are trusted; n >= 33 needs C32 (n 33-63) and larger n is out of reach this way.
Recheck: `gh run download RUN --repo viftode4/slime-e64-treedepth`, then for the cc runs `grep -c '^a ' cc-input/cubes.txt` against the sum of `grep -c 'Number of graphs' cc-nN-part*/solve.txt`, and `grep 'Number of graphs' ... | tail -1` is 0 in every part; for plain runs `Result: 20` in r.txt means UNSAT. Rebuild: SMS commit as cloned in workflows, `python sms_lemma.py N 1` with forb.txt as written in the workflow.
Made by SLIME

## Lemma that did not help (22 Dec 2026, run 51099152778, sms9)
sms_lemma.py with lemma=2 adds L1 (every vertex has a neighbour of degree exactly 3; otherwise deleting the vertex leaves a smaller counterexample). n=24 {C8} control still returns the same 4 graphs (95 s). n=25 {C8,C16}: UNSAT 230 s (206 s without L1); n=26: UNSAT 507 s (298 s without). Slower, so L1 is not used in the n=30..32 results. Runs for n=27..29 were cancelled to free runners.
Made by SLIME

## Prior art found 22 Dec 18:55 UTC (corrects the framing above)
arXiv 2609.28594 (Ducoffe, Dumitru, 23 Sep 2026) states in its abstract: conjecture verified for all graphs of order <= 40, all bipartite graphs <= 66, all cubic graphs <= 48. So the n <= 32 SMS runs above reproduce a smaller range than the published one; they are not a new bound. Earlier text citing arXiv 2609.04686 (>= 24) was out of date. The n = 33 run (Actions 51084946439) was cancelled at 18:5x UTC with 10 of 17 jobs done: it could not pass the holder (40), and the result would only repeat theirs. Recheck of the holder: https://arxiv.org/abs/2609.28594 (abstract). Only the DRAT-verified tree-depth <= 6 / <= 7 results above are ours with a proof anyone can run.

## Prior-art check for the tree-depth results (22 Dec 2026, 20:2x UTC)
Read the full text of arXiv 2609.28594 (Ducoffe, Dumitru; pdftotext of the arXiv PDF). It does not mention tree-depth. Its only related remark (Section 6): any counter-example is K4-free and K2,2-free, "which implies bounded treewidth for certain classes of graphs [9]. The latter could help in proving the conjecture for new classes of graphs", i.e. bounded treewidth is named as an open direction. Its list of classes where the conjecture is known: chordal, distance-hereditary, cop-win, weakly modular, diameter 2 (Carr), 3-connected cubic planar, all graphs <= 40 (abstract; the body text cites 31 for general graphs [Balaji, SMS] and 58 for bipartite cubic). A web search for the conjecture with treewidth, pathwidth or tree-depth found nothing. Related known class: P13-free graphs (Hegde, Sandeep, Shashank, arXiv 2410.22842); tree-depth <= 3 only forces no path on 8 vertices, so it falls inside that class, tree-depth 6 and 7 do not.
So as far as I could find, tree-depth <= 6 (DRAT-verified, lemmas on paper) and <= 7 (DRAT-verified on 2 of 3 seeds, lemmas and LEX/DEG4 on paper) are not covered by published work. Not a proof of novelty: one paper and one search. Recheck: pdf at arxiv.org/pdf/2609.28594, search the text for "tree-depth".
