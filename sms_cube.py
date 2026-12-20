"""Cube generation test: python sms_cube.py N lemma CUTOFF cnf_out  (writes cnf to cnf_out, cubes to stdout)"""
import sys
from itertools import combinations
from pysms.graph_builder import GraphEncodingBuilder
n = int(sys.argv[1]); lemma = int(sys.argv[2]); cutoff = sys.argv[3]; cnf = sys.argv[4]
g = GraphEncodingBuilder(n, DEBUG=1)
g.ckFree(4)
ge4 = []
for u in g.V:
    c = g.counterFunction([g.var_edge(u, v) for v in g.V if v != u], 4, atLeast=3)
    ge4.append(c[3])
if lemma:
    for u, v in combinations(g.V, 2):
        g.append([-g.var_edge(u, v), -ge4[u], -ge4[v]])
g.solve(allGraphs=True, hideGraphs=True, cnfFile=cnf,
        args_SMS=f"--forbidden-subgraph-file forb.txt --simple-assignment-cutoff {cutoff}")
