# Erdos #64: does a graph on n vertices, min degree>=3, edge-minimal (every edge has a degree-3 endpoint), with no cycle of length 4,8,16,(32) exist?
import sys, itertools, time, random
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]); bad=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [L for L in (4,8,16,32,64) if L<=n]
random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 1)
nv=0
def new():
    global nv; nv+=1; return nv
E={}
for i in range(n):
    for j in range(i+1,n): E[(i,j)]=new()
def ev(a,b): return E[(a,b)] if a<b else E[(b,a)]
S=Cadical153()
top=nv
H=[]
for v in range(n):
    lits=[ev(v,w) for w in range(n) if w!=v]
    enc=CardEnc.atleast(lits=lits,bound=3,top_id=top,encoding=EncType.seqcounter); top=max(top,enc.nv)
    for c in enc.clauses: S.add_clause(c)
    h=top+1; top+=1; H.append(h)       # h true if deg>3
    enc=CardEnc.atmost(lits=lits,bound=3,top_id=top,encoding=EncType.seqcounter); top=max(top,enc.nv)
    for c in enc.clauses: S.add_clause(c+[h])
for (u,v),x in E.items(): S.add_clause([-x,-H[u],-H[v]])
# C4 exact
for x in range(n):
    for y in range(x+1,n):
        for w1,w2 in itertools.combinations([w for w in range(n) if w not in (x,y)],2):
            S.add_clause([-ev(x,w1),-ev(w1,y),-ev(y,w2),-ev(w2,x)])
# symmetry: vertex 0 has degree 3 (exists, edge-min => some deg3 vertex), neighbours 1,2,3
for j in (1,2,3): S.add_clause([ev(0,j)])
for j in range(4,n): S.add_clause([-ev(0,j)])
# neighbours of 0 are pairwise nonadjacent not forced (C3 allowed). 
def cycles(adj,L,K=300,lim=300000):
    out=[];seen=set();cnt=[0]
    verts=list(adj); random.shuffle(verts); done=set()
    for s in verts:
        path=[s];vis={s}
        def dfs(p):
            cnt[0]+=1
            if cnt[0]>lim or len(out)>=K: return
            for q in adj[p]:
                if q==s and len(path)==L:
                    k=tuple(sorted(path))+tuple(path[:2]) if False else frozenset(zip(path,path[1:]+[s]))
                    k=frozenset(frozenset(e) for e in zip(path,path[1:]+[s]))
                    if k not in seen: seen.add(k); out.append(list(path))
                elif q not in vis and q not in done and len(path)<L:
                    vis.add(q);path.append(q);dfs(q);path.pop();vis.discard(q)
        dfs(s); done.add(s)
        if cnt[0]>lim or len(out)>=K: break
    return out
t0=time.time(); it=0; learned=0
while True:
    it+=1
    if not S.solve(): print("n",n,"UNSAT iters",it,"learned",learned,round(time.time()-t0),"s",flush=True); break
    m=set(l for l in S.get_model() if l>0)
    adj={i:[] for i in range(n)}
    for (u,v),x in E.items():
        if x in m: adj[u].append(v); adj[v].append(u)
    f=False
    for L in bad:
        for c in cycles(adj,L):
            S.add_clause([-ev(c[i],c[(i+1)%L]) for i in range(L)]); learned+=1; f=True
    if not f: print("n",n,"CANDIDATE",sorted((u,v) for (u,v),x in E.items() if x in m),flush=True); break
