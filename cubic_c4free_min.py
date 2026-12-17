def search(n):
    deg=[0]*n; adj=[set() for _ in range(n)]; found=[]
    def c4_with(u,v):
        for a in adj[u]:
            if a==v: continue
            for b in adj[v]:
                if b==u or b==a: continue
                if b in adj[a]: return True
        return False
    def rec():
        if found: return
        i=next((k for k in range(n) if deg[k]<3),None)
        if i is None: found.append([sorted(s) for s in adj]); return
        for j in range(i+1,n):
            if deg[j]<3 and j not in adj[i] and not c4_with(i,j):
                adj[i].add(j);adj[j].add(i);deg[i]+=1;deg[j]+=1
                rec()
                adj[i].discard(j);adj[j].discard(i);deg[i]-=1;deg[j]-=1
                if found: return
    rec(); return found
for n in range(4,13,2):
    r=search(n); print(n, 'exists' if r else 'none', r[0] if r else '')
