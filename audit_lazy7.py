# Audit of the CNF dumped by td_sat7.py (args 7 3 4,8,16,32,64 300, LAZYC4=1 LEX=1 DEG4=1).
# usage: python audit_lazy7.py td_sat7.py final.cnf
import sys, os
src_path, cnf_path = sys.argv[1], sys.argv[2]
for k in ('LAZYC4','LEX','DEG4'): os.environ[k]='1'
head=open(src_path).read().split("it=0; t0=time.time()")[0]
sys.argv=['x','7','3','4,8,16,32,64','300']
g={}
exec(compile(head,'td_sat7_head','exec'),g)
base=g['S'].cl; E=g['E']; BAD={4,8,16,32,64}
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
assert clauses[:nb]==base, "base prefix differs"
print("base prefix identical: OK")
lens={}; bad_cls=0
for c in clauses[nb:]:
    ok = all(l<0 and -l in var2edge for l in c) and len(c) in BAD and len(set(c))==len(c)
    if ok:
        edges=[var2edge[-l] for l in c]
        adj={}
        for a,b in edges: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
        ok = len(adj)==len(c) and all(len(v)==2 for v in adj.values())
        if ok:
            s=next(iter(adj)); prev=None; cur=s; n=0
            while True:
                nxt=[w for w in adj[cur] if w!=prev][0]
                prev,cur=cur,nxt; n+=1
                if cur==s or n>len(c): break
            ok=(n==len(c))
    if ok: lens[len(c)]=lens.get(len(c),0)+1
    else: bad_cls+=1
print("lazy clauses that are a simple edge-cycle:",lens)
print("failing:",bad_cls)
print("AUDIT","PASS" if bad_cls==0 else "FAIL")
