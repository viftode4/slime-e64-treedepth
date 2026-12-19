import sys, itertools, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
t=int(sys.argv[1]); leafcap=int(sys.argv[2]); bad=[int(x) for x in sys.argv[3].split(',')]
# nodes by heap index with branching b, levels 0..t-1
par={0:None}; lvl={0:0}; kids={0:[]}; N=1; frontier=[0]
for d in range(1,t):
    nf=[]
    for u in frontier:
        # td_sat4: root-relaxed template (bin/think 18 Dec 09:43, Lemmas 1-4). d = depth of u (1=root).
        if d==1: nchild=1
        elif d==t-1: nchild=(d-1)//2
        else: nchild=max(3,3*d-5)
        for _ in range(nchild):
            v=N;N+=1;par[v]=u;lvl[v]=d;kids[v]=[];kids[u].append(v);nf.append(v)
    frontier=nf
anc={v:[] for v in range(N)}
for v in range(N):
    u=par[v]
    while u is not None: anc[v].append(u);u=par[u]
nv=0
def new():
    global nv; nv+=1; return nv
P=[new() for _ in range(N)]
E={}
for v in range(N):
    for u in anc[v]: E[(u,v)]=new()
def ev(a,c): return E[(a,c)] if (a,c) in E else E[(c,a)]
nb=[[] for _ in range(N)]
for (u,v) in E: nb[u].append(v); nb[v].append(u)
class Rec:
    def __init__(s): s.S=Cadical153(); s.cl=[]
    def add_clause(s,c): s.cl.append(list(c)); s.S.add_clause(c)
    def solve(s): return s.S.solve()
    def get_model(s): return s.S.get_model()
S=Rec()
S.add_clause([P[0]])
for v in range(1,N): S.add_clause([-P[v],P[par[v]]])
for (u,v),x in E.items(): S.add_clause([-x,P[u]]); S.add_clause([-x,P[v]])
for v in range(N):
    ks=kids[v]
    for i in range(len(ks)-1): S.add_clause([-P[ks[i+1]],P[ks[i]]])
# --- sibling lex-leader (bin/think 19 Dec 17:46, way 1): vec(T_c) >=lex vec(T_c') for adjacent siblings.
import os as _os
if _os.environ.get('LEX')=='1':
    def pre(c):
        o=[c]
        for k in kids[c]: o+=pre(k)
        return o
    def vec(c):
        X=[]
        for x in pre(c):
            X.append(P[x])
            for a in reversed(anc[x]): X.append(E[(a,x)])   # anc[x] is bottom-up; top-down here
        return X
    nlex=0
    for u in range(N):
        ks=kids[u]
        for i in range(len(ks)-1):
            X=vec(ks[i]); Y=vec(ks[i+1]); assert len(X)==len(Y)
            e=None
            for j,(x,y) in enumerate(zip(X,Y)):
                if j==0: S.add_clause([x,-y])   # first position: x>=y
                else:
                    S.add_clause([-e,x,-y])
                if j==len(X)-1: break
                ne=new()
                if j==0: S.add_clause([x,y,ne]); S.add_clause([-x,-y,ne])
                else: S.add_clause([-e,x,y,ne]); S.add_clause([-e,-x,-y,ne])
                e=ne; nlex+=1
    print("lex aux",nlex,flush=True)
top=nv
for v in range(N):
    lits=[ev(v,w) for w in nb[v]]
    need=1 if v==0 else 3
    if len(lits)<need: S.add_clause([-P[v]]); continue
    enc=CardEnc.atleast(lits=lits,bound=need,top_id=top,encoding=EncType.seqcounter)
    top=max(top,enc.nv)
    for c in enc.clauses: S.add_clause(c+[-P[v]])
import os
if os.environ.get('DEG4')=='1':
    # edge-minimal counterexample (|V|,|E| lexicographic): every edge has an endpoint of degree exactly 3
    H=[]
    for v in range(N):
        h=top+1; top+=1; H.append(h)
        lits=[ev(v,w) for w in nb[v]]
        if len(lits)>3:
            enc=CardEnc.atmost(lits=lits,bound=3,top_id=top,encoding=EncType.seqcounter)
            top=max(top,enc.nv)
            for c in enc.clauses: S.add_clause(c+[h])
    for (u,v),x in E.items(): S.add_clause([-x,-H[u],-H[v]])
nv=top
import os
LAZY=os.environ.get('LAZYC4')=='1'
# C4 clauses
nbset=[set(x) for x in nb]
n4=0
for x in range(N if not LAZY else 0):
    for y in range(x+1,N):
        com=sorted(nbset[x]&nbset[y])
        for w1,w2 in itertools.combinations(com,2):
            S.add_clause([-ev(x,w1),-ev(w1,y),-ev(y,w2),-ev(w2,x)]); n4+=1
MAXV=os.environ.get('MAXV')
if MAXV:
    enc=CardEnc.atmost(lits=P,bound=int(MAXV),top_id=nv,encoding=EncType.seqcounter)
    nv=max(nv,enc.nv)
    for c in enc.clauses: S.add_clause(c)
print("N",N,"edges",len(E),"c4 clauses",n4,flush=True)
sys.setrecursionlimit(10000)
import random
K=int(sys.argv[4]) if len(sys.argv)>4 else 300
def find_cycles(adj,L,lim=400_000):
    cnt=[0]; out=[]; seen=set()
    verts=sorted(adj); random.shuffle(verts)
    for s in verts:
        path=[s]; vis={s}
        def dfs(p):
            cnt[0]+=1
            if cnt[0]>lim or len(out)>=K: return
            for q in adj[p]:
                if q==s and len(path)==L:
                    key=frozenset(zip(path,path[1:]+[s])) if False else frozenset(path)
                    k2=tuple(sorted(path))
                    if k2 not in seen: seen.add(k2); out.append(list(path))
                elif q not in vis and len(path)<L and q not in done:
                    vis.add(q);path.append(q)
                    dfs(q)
                    path.pop();vis.discard(q)
        done=set(v for v in verts[:verts.index(s)])
        dfs(s)
        if cnt[0]>lim or len(out)>=K: break
    return out
import signal, glob, gzip
LEARN=[]   # blocking clauses as lists of (u,v) node pairs
LSEEN=set()
from array import array
def addcyc(c):
    L=len(c); es=[(c[i],c[(i+1)%L]) for i in range(L)]
    key=hash(frozenset((min(a,b),max(a,b)) for a,b in es))
    if key in LSEEN: return False
    LSEEN.add(key); LEARN.append(array('H',c))
    S.S.add_clause([-ev(a,b) for a,b in es]); return True
LOADFRAC=float(os.environ.get('LOADFRAC','1'))
for fn in sorted(glob.glob(os.environ['LEARN_IN'])) if os.environ.get('LEARN_IN') else []:
    n0=len(LEARN)
    held=None
    try:
        for line in gzip.open(fn,'rt'):
            if held is not None and held.endswith('\n'):
                xs=list(map(int,held.split()))
                if xs and random.random()<LOADFRAC: addcyc(xs)
            held=line
        # a clean end: the last line is complete too
        if held is not None and held.endswith('\n'):
            xs=list(map(int,held.split()))
            if xs and random.random()<LOADFRAC: addcyc(xs)
    except (EOFError,OSError,ValueError) as e:
        print("truncated/corrupt",fn,type(e).__name__,"dropped the line in flight",flush=True)
    print("loaded",fn,len(LEARN)-n0,"new",flush=True)
def dump_learn(*a):
    fn=os.environ.get('LEARN_OUT')
    if fn:
        tmp=fn+'.tmp'
        with gzip.open(tmp,'wt') as f:
            for c in LEARN: f.write(" ".join(map(str,c))+"\n")
        os.replace(tmp,fn)
    if a: sys.exit(0)
signal.signal(signal.SIGTERM,dump_learn)
it=0; t0=time.time()
while True:
    it+=1
    if not S.solve():
        print("UNSAT after",it,"iters",round(time.time()-t0),"s")
        if os.environ.get('DUMP'):
            for c in LEARN:
                L=len(c); S.cl.append([-ev(c[i],c[(i+1)%L]) for i in range(L)])
            mv=max(abs(l) for c in S.cl for l in c)
            with open(os.environ['DUMP'],'w') as f:
                f.write("p cnf %d %d\n"%(mv,len(S.cl)))
                for c in S.cl: f.write(" ".join(map(str,c))+" 0\n")
            print("dumped",len(S.cl),"clauses",flush=True)
        break
    m=set(l for l in S.get_model() if l>0)
    adj={}
    for (u,v),x in E.items():
        if x in m: adj.setdefault(u,[]).append(v); adj.setdefault(v,[]).append(u)
    found=False
    for L in bad:
        cs=find_cycles(adj,L)
        for c in cs:
            addcyc(c); found=True
    if not found:
        print("COUNTEREXAMPLE-CANDIDATE n=",len(adj)); print(sorted((min(u,v),max(u,v)) for u in adj for v in adj[u] if u<v)); break
    if it%20==0: print("iter",it,"n",len(adj),"learned",len(LEARN),round(time.time()-t0),"s",flush=True)
    if it%200==0: dump_learn()
