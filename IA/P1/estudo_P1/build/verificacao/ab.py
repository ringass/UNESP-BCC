import sys, string
INF=float('inf')
def fmt(x): return '-inf' if x==-INF else ('+inf' if x==INF else str(x))
class N:
    def __init__(s, spec):
        s.leaf = not isinstance(spec, list)
        s.val = spec if s.leaf else None
        s.ch = [] if s.leaf else [N(c) for c in spec]
def label(root):
    # internal nodes BFS letters, leaves L1.. left->right
    q=[root]; i=0; leaves=[]
    while q:
        nq=[]
        for n in q:
            if n.leaf: continue
            n.name=string.ascii_uppercase[i]; i+=1
            nq+=n.ch
        q=nq
    def dfs(n):
        if n.leaf: leaves.append(n); n.name=f"L{len(leaves)}"
        for c in n.ch: dfs(c)
    dfs(root); return leaves
def mm(n, mx):
    if n.leaf: n.mm=n.val; return n.val
    vals=[mm(c, not mx) for c in n.ch]
    n.mm = max(vals) if mx else min(vals); return n.mm
def leavesof(n):
    return [n] if n.leaf else sum((leavesof(c) for c in n.ch),[])
log=[]; visited=[]
def ab(n, a, b, mx, d=0):
    if n.leaf: visited.append(n); return n.val
    log.append("  "*d+f"{n.name} ({'MAX' if mx else 'MIN'}) entra a={fmt(a)} b={fmt(b)}")
    v = -INF if mx else INF
    for i,c in enumerate(n.ch):
        r = ab(c, a, b, not mx, d+1)
        if mx:
            v=max(v,r); a=max(a,v)
        else:
            v=min(v,r); b=min(b,v)
        log.append("  "*d+f"  {n.name} recebe {c.name}={fmt(r)} -> v={fmt(v)} a={fmt(a)} b={fmt(b)}")
        if a>=b and i<len(n.ch)-1:
            pr=[x.name+'('+str(x.val)+')' for cc in n.ch[i+1:] for x in leavesof(cc)]
            log.append("  "*d+f"  *** CORTE em {n.name}: a={fmt(a)} >= b={fmt(b)}; podados filhos {[cc.name for cc in n.ch[i+1:]]} folhas {pr}")
            break
    n.ab=v
    log.append("  "*d+f"{n.name} devolve {fmt(v)}")
    return v
def run(spec, title=""):
    global log, visited
    log=[]; visited=[]
    r=N(spec); L=label(r); mm(r,True)
    print("=====",title)
    def show(n):
        if not n.leaf:
            print(f"  {n.name}: minimax={n.mm}  filhos={[c.name for c in n.ch]}")
            for c in n.ch: show(c)
    show(r)
    ab(r,-INF,INF,True)
    print("\n".join(log))
    best=[c.name for c in r.ch if c.mm==r.mm]
    print("raiz",r.mm,"melhor filho(s)",best)
    vs=set(id(x) for x in visited)
    print("visitadas",len(visited),"podadas",[x.name+'('+str(x.val)+')' for x in L if id(x) not in vs])
    print("folhas:", " ".join(f"{x.name}={x.val}" for x in L))
    return r
if __name__=="__main__":
    import json
    trees=json.load(open(sys.argv[1]))
    for t,s in trees.items(): run(s,t)
