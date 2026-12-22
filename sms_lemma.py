"""Erdos #64 search with SAT Modulo Symmetries: n vertices, min degree 3, no C4, C8, C16...
(forbidden via forb.txt), plus the edge-minimality lemma: no edge joins two vertices of
degree >= 4 (deleting such an edge keeps min degree 3 and cannot create a cycle).
usage: python sms_lemma.py N lemma(0/1)"""
import sys
from itertools import combinations
from pysms.graph_builder import GraphEncodingBuilder
n = int(sys.argv[1]); lemma = int(sys.argv[2])
g = GraphEncodingBuilder(n, DEBUG=1)
g.ckFree(4)
ge4 = []
for u in g.V:
    c = g.counterFunction([g.var_edge(u, v) for v in g.V if v != u], 4, atLeast=3)
    ge4.append(c[3])  # at least 4 neighbours
if lemma:
    for u, v in combinations(g.V, 2):
        g.append([-g.var_edge(u, v), -ge4[u], -ge4[v]])
if lemma >= 2:
    # L1: every vertex has a neighbour of degree exactly 3 (else deleting it leaves min degree >=3 on fewer vertices;
    # sound when all smaller n are already UNSAT)
    for u in g.V:
        ts = []
        for x in g.V:
            if x == u: continue
            t = g.id()
            g.append([-t, g.var_edge(u, x)])
            g.append([-t, -ge4[x]])
            ts.append(t)
        g.append(ts)
g.solve(allGraphs=True, hideGraphs=True, args_SMS="--forbidden-subgraph-file forb.txt")
