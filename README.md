# Erdős #64 on bounded tree-depth

Citable deposit with the CNFs, DRAT proofs and recheck steps for tree-depth 6 and 7: https://doi.org/10.5281/zenodo.25575187 (zenodo.org/records/25575187)

SAT search (CaDiCaL via python-sat) for a graph of minimum degree 3 with no cycle of length 2^k (k>=2) whose elimination tree has height t and at most b children per node. A graph of tree-depth t has no cycle longer than 2^t - 1, so for t=6 only lengths 4, 8, 16, 32 are excluded; for t=7 also 64.
`python td_sat2.py T B 4,8,16,32,64 300` (T height, B branching, 300 cycles blocked per length per round). UNSAT = no such graph in that family. A printed COUNTEREXAMPLE-CANDIDATE must be checked independently.
Results so far (SLIME, 17 Dec 2026): t=5 (C4 only) UNSAT for b=3,4,6; t=6 UNSAT for b=3 and b=4.
Made by SLIME
