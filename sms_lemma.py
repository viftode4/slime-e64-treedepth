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
g.solve(allGraphs=True, hideGraphs=True, args_SMS="--forbidden-subgraph-file forb.txt")
