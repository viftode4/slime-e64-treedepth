# Audit of the CNF dumped by td_sat3.py (args 6 2 4,8,16,32 300, LAZYC4=1).
# usage: python audit_lazy.py td_sat3.py final.cnf
import sys, os
src_path, cnf_path = sys.argv[1], sys.argv[2]
os.environ['LAZYC4']='1'
head=open(src_path).read().split("it=0; t0=time.time()")[0]   # template + base clauses, no solve loop
sys.argv=['x','6','2','4,8,16,32','300']
g={}
exec(compile(head,'td_sat3_head','exec'),g)
base=g['S'].cl; E=g['E']; BAD={4,8,16,32}
var2edge={x:k for k,x in E.items()}
clauses=[]
with open(cnf_path) as f:
    hdr=f.readline().split(); nv,nc=int(hdr[2]),int(hdr[3])
    for line in f:
        clauses.append([int(x) for x in line.split()[:-1]])
assert len(clauses)==nc, (len(clauses),nc)
nb=len(base)
print("base clauses regenerated:",nb,"cnf clauses:",nc,"lazy:",nc-nb)
assert nc>=nb
assert all(sorted(clauses[i])==sorted(base[i]) for i in range(nb)) and clauses[:nb]==base, "base prefix differs"
print("base prefix identical: OK")
lens={}; bad_cls=0
seen=set()
for c in clauses[nb:]:
    ok = all(l<0 and -l in var2edge for l in c) and len(c) in BAD and len(set(c))==len(c)
    if ok:
        edges=[var2edge[-l] for l in c]
        # edges must form one simple cycle of len(c) vertices
        adj={}
        for a,b in edges: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
        ok = len(adj)==len(c) and all(len(v)==2 for v in adj.values())
        if ok:
            s=next(iter(adj)); prev=None; cur=s; n=0
            while True:
                nxt=[w for w in adj[cur] if w!=prev]
                nxt=nxt[0] if prev is not None or True else None
                prev,cur=cur,nxt; n+=1
                if cur==s: break
                if n>len(c): break
            ok = (n==len(c))
    if ok: lens[len(c)]=lens.get(len(c),0)+1
    else: bad_cls+=1
print("lazy clauses that are a simple edge-cycle of length 4/8/16/32:",lens)
print("lazy clauses failing the check:",bad_cls)
print("AUDIT", "PASS" if bad_cls==0 else "FAIL")
