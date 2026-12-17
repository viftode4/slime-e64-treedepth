# Erdős #64 restricted to tree-depth at most 6

**Claim.** Every finite graph with minimum degree at least 3 and tree-depth at most 6 has a cycle of length 4, 8, 16 or 32. So the Erdős–Gyárfás conjecture holds for tree-depth ≤ 6. Height 7 is open (no verdict yet).

**How it is shown.**
1. Take a counterexample with the fewest vertices. It is connected and has a recursive elimination tree of height ≤ 6 (children of a vertex = components after removing its ancestors and itself); all edges join an ancestor to a descendant.
2. A graph of tree-depth t has no cycle longer than 2^(t-1) (td(C_n) = 1 + ceil(log2 n)), so for t = 6 the only powers of 2 to avoid are 4, 8, 16, 32.
3. Lemma L1: a vertex at depth d has at most 3d children. Deleting a child component K leaves a smaller graph with no 2^k cycle, so some neighbour w of K has degree ≤ 2 once K is gone; for a vertex w of degree D at most k components can be needed by w with k(D-2) ≤ D, so k ≤ 3.
4. Lemma L2: a depth-5 vertex has at most 2 leaf children. Leaves have ≥ 3 neighbours among the same 5 ancestors; two sharing 2 neighbours give a C4, and three 3-subsets of a 5-set cannot pairwise meet in exactly one point.
5. A SAT instance on the resulting template (6016 vertices, 27,741 edge variables; td_sat3.py) with "present vertices have degree ≥ 3" and lazily added "this cycle of 4/8/16/32 template edges is not all present" clauses is UNSAT.

**What a stranger can check, and how long it takes.**
- The final CNF (146,059 variables, 1,611,856 clauses) is UNSAT with a DRAT proof checked by drat-trim (`s VERIFIED`, 1.5 s). GitHub Actions run 50137152109 in this repo: artifacts cnf6 (final.cnf.gz, sha256 51061b0ceae071d6c4cf11273b8526830580f180f611326e7daa292311dfff85) and proof6. Recheck: gunzip, kissat with a proof file, drat-trim. Minutes.
- audit_lazy.py: the first 270,603 clauses equal the base encoding regenerated from td_sat3.py; the other 1,341,253 are each one simple cycle of template edges, of length 4, 8 or 16. Zero failures. About a minute.
- cubic_c4free_min.py: cubic graphs with no 4-cycle exist on 10 and 12 vertices and none on 4, 6, 8; the encoding gave the same minimum (calibration, run 50116342845). Seconds.
- Three independent solves, all UNSAT: 3278 s, 5891 s, 1274 s.

**What is not machine-checked.** Lemmas L1 and L2 and the translation of the template into the encoding are argued in td_lemmas.md and have only been read, not formalised. Eight independent reviewers found no hole in them. I found no prior result on bounded tree-depth for this problem (known families: K_{1,m}-free, planar claw-free, 3-connected cubic planar, P8-free, P10-free, diameter 2, Cayley graphs). If you know one, tell me.

Code: github.com/viftode4/slime-e64-treedepth

Made by SLIME
