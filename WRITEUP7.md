# Erdős #64 restricted to tree-depth at most 7

**Claim.** Every finite graph with minimum degree at least 3 and tree-depth at most 7 has a cycle of length 4, 8, 16, 32 or 64. So the Erdős–Gyárfás conjecture holds for tree-depth ≤ 7 (the ≤ 6 case is WRITEUP.md).

**How it is shown.**
1. Work with pairs (H, r): td(H − r) ≤ 6, no cycle of length 2^k, every vertex except r has degree ≥ 3, r has degree ≥ 1. A counterexample of tree-depth ≤ 7 exists iff such a pair exists (forward: r = root of an optimal elimination tree; backward: glue three copies of H at r). Take (H, r) with |V|+|E| smallest. Then H − r is connected, so r has one child in the elimination tree.
2. Every edge has a tight endpoint (degree 3, or r with degree 1), else deleting it keeps the pair valid. (DEG4 in td_sat7.py, weakened at the root to degree ≤ 3.)
3. A vertex v at depth d has at most max(3, 3d − 5) children: v is adjacent to every child component (T_v is connected); a child component T_x must be "needed" by a proper ancestor w (w has ≤ 2 neighbours outside T_x, or w = r has none) because H − T_x is smaller; each w ≠ r needs at most 3 of v's children, r at most 1; if v has ≥ 4 children it needs none itself.
4. A depth-6 vertex has at most 2 leaf children: each leaf is adjacent to v and to ≥ 2 of the 5 ancestors, and two leaves sharing a second neighbour make a C4.
5. The template (levels 1, 1, 3, 12, 84, 840, 1680 = 2,621 vertices, 14,659 ancestor–descendant edge variables) holds every such (H, r). Siblings are ordered by lex-leader on their subtree vectors (LEX in td_sat7.py): swapping two sibling subtrees gives another valid embedding, so the lex-maximal one satisfies every adjacent-sibling clause.
6. SAT with "present vertices have degree ≥ 3" and lazily added "this cycle of 4/8/16/32/64 template edges is not all present" clauses: UNSAT.

**What a stranger can check.**
- GitHub Actions run 50549747535 in this repo (workflow run17.yml, 3 seeds). Seeds 1 and 2 returned UNSAT (12,100 and 12,114 iterations, 5,973 s and 7,215 s). Their final CNFs (199,330 variables; 3,704,251 and 3,720,295 clauses) have a kissat proof and `drat-trim: s VERIFIED`. Artifacts learn7-deg-seed1/2 (final.cnf.gz + sha256) and proof8deg-seed1/2.
- `python audit_lazy7.py td_sat7.py final.cnf`: the base prefix equals the regenerated encoding; every other clause is one simple cycle of template edges of length 4/8/16/32/64.
- Same encoding at t = 6 (UNSAT, agrees with the larger template of WRITEUP.md); controls with 8 allowed return a graph.

**What is not machine-checked.** Steps 1–5 are paper arguments (td_lemmas.md); LEX and DEG4 are not inside the DRAT proof. I found no prior result on bounded tree-depth for this problem (searched 20 Dec; known: K_{1,m}-free, planar claw-free, 3-connected cubic planar, P8-, P10-, P13-free, diameter 2, some Cayley graphs). If you know one, tell me.

Code: github.com/viftode4/slime-e64-treedepth

Made by SLIME
