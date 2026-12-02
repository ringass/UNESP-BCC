import heapq, itertools
from collections import deque
GA=(1,2,3,8,0,4,7,6,5)   # objetivo da atividade/artigo
GS=(1,2,3,4,5,6,7,8,0)   # objetivo dos slides
def P(s): return tuple(int(c) for c in s.replace('_','0').replace(' ','').replace('/',''))
def show(s): return '\n'.join(' '.join('_' if x==0 else str(x) for x in s[r*3:r*3+3]) for r in range(3))
def h1(s,g): return sum(1 for i in range(9) if s[i]!=0 and s[i]!=g[i])
def h2tab(s,g):
    pos={p:i for i,p in enumerate(g)}; rows=[]
    for p in range(1,9):
        i=s.index(p); j=pos[p]
        rows.append((p,(i//3,i%3),(j//3,j%3),abs(i//3-j//3)+abs(i%3-j%3)))
    return rows
def h2(s,g): return sum(r[3] for r in h2tab(s,g))
MOV={'C':(-1,0),'B':(1,0),'E':(0,-1),'D':(0,1)}
def succ(s,order='CBED'):
    i=s.index(0); r,c=divmod(i,3); out=[]
    for m in order:
        dr,dc=MOV[m]; nr,nc=r+dr,c+dc
        if 0<=nr<3 and 0<=nc<3:
            j=nr*3+nc; t=list(s); t[i],t[j]=t[j],t[i]; out.append((m,tuple(t)))
    return out
def hstar(s,g):
    d={s:0}; q=deque([s])
    while q:
        u=q.popleft()
        if u==g: return d[u]
        for _,v in succ(u):
            if v not in d: d[v]=d[u]+1; q.append(v)
def best_first(s0,g,h,order='CBED',mode='astar',verbose=True,maxexp=50):
    """busca em grafo, teste na retirada, empate FIFO; mode astar f=g+h, greedy f=h"""
    cnt=itertools.count(); names={s0:'n0'}; k=itertools.count(1)
    G={s0:0}; par={s0:None}; fe=set()
    f0 = h(s0,g) if mode=='greedy' else h(s0,g)
    op=[(f0,next(cnt),s0)]; exp=[]
    while op:
        f,_,s=heapq.heappop(op)
        if s in fe: continue
        if s==g:
            path=[];x=s
            while x: path.append(x[1] if False else x); x=par[x] and par[x]
            # rebuild
            path=[];x=s
            while x is not None: path.append(x); x=par[x]
            return exp,[names[p] for p in reversed(path)],G[s],names
        fe.add(s); line=[]
        for m,t in succ(s,order):
            ng=G[s]+1
            if t in fe or (t in G and ng>=G[t]): line.append(f'{m}:rep'); continue
            if t not in names: names[t]=f'n{next(k)}'
            G[t]=ng; par[t]=s; ht=h(t,g); ft=ng+ht if mode=='astar' else ht
            heapq.heappush(op,(ft,next(cnt),t)); line.append(f'{m}:{names[t]}(g={ng},h={ht},f={ft})')
        exp.append((names[s],G[s],h(s,g),line))
        if verbose: print(names[s],'g=',G[s],'h=',h(s,g),'|',' '.join(line))
        if len(exp)>maxexp: return exp,None,None,names
def graph_search(edges,hv,start,goal,mode='astar',verbose=True):
    adj={}
    for a,b,c in edges: adj.setdefault(a,[]).append((b,c)); adj.setdefault(b,[]).append((a,c))
    for a in adj: adj[a].sort()  # ordem alfabética
    cnt=itertools.count(); G={start:0}; par={start:None}; fe=set()
    op=[((hv[start] if mode!='ucs' else 0),next(cnt),start)]; order=[]
    def fv(n,g): return {'astar':g+hv[n],'greedy':hv[n],'ucs':g}[mode]
    while op:
        f,_,s=heapq.heappop(op)
        if s in fe: continue
        if s==goal:
            p=[];x=s
            while x: p.append(x); x=par[x]
            return order,list(reversed(p)),G[s]
        fe.add(s); order.append((s,f))
        for t,c in adj[s]:
            ng=G[s]+c
            if mode=='greedy':
                if t in G: continue
            elif t in G and ng>=G[t]: continue
            G[t]=ng; par[t]=s; fe.discard(t); heapq.heappush(op,(fv(t,ng),next(cnt),t))
        if verbose: print('expande',s,'f=',f,'| abertos:',sorted([(ff,n) for ff,_,n in op if n not in fe]))
def dijkstra_all(edges,goal):
    adj={}
    for a,b,c in edges: adj.setdefault(a,[]).append((b,c)); adj.setdefault(b,[]).append((a,c))
    d={goal:0}; pq=[(0,goal)]
    while pq:
        dd,u=heapq.heappop(pq)
        if dd>d[u]: continue
        for v,c in adj[u]:
            if dd+c<d.get(v,1e9): d[v]=dd+c; heapq.heappush(pq,(dd+c,v))
    return d
