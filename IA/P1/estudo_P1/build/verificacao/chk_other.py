import heapq, itertools
G="123804765"
def pos(s,c): i=s.index(c); return divmod(i,3)
def h1(s): return sum(1 for c in s if c!='0' and s.index(c)!=G.index(c))
def h2(s): return sum(abs(pos(s,c)[0]-pos(G,c)[0])+abs(pos(s,c)[1]-pos(G,c)[1]) for c in s if c!='0')
def succ(s):
    i=s.index('0'); r,c=divmod(i,3); out=[]
    for nm,dr,dc in [('E',0,-1),('D',0,1),('S',-1,0),('I',1,0)]:
        rr,cc=r+dr,c+dc
        if 0<=rr<3 and 0<=cc<3:
            j=rr*3+cc; l=list(s); l[i],l[j]=l[j],l[i]; out.append((nm,''.join(l)))
    return out
def astar(s,h):
    cnt=itertools.count(); op=[(h(s),next(cnt),0,s,[])]; closed=set(); exp=0
    while op:
        f,_,g,x,p=heapq.heappop(op)
        if x in closed: continue
        if x==G: return g,p,exp
        closed.add(x); exp+=1
        for nm,y in succ(x):
            if y not in closed: heapq.heappush(op,(g+1+h(y),next(cnt),g+1,y,p+[nm]))
for s in ["130825746","283164705"]:
    print(s,'h1',h1(s),'h2',h2(s),'A*h2',astar(s,h2),'A*h1',astar(s,h1))
for nm,y in succ("283164705"): print(nm,y,h1(y),h2(y))
print('sim5',h1("723804561"),h2("723804561"))
# busca cega tree
T={'S':[('A',2),('B',1),('C',4)],'A':[('D',3),('H',1)],'B':[('E',1),('F',6)],'C':[('G2',1)],'D':[('G1',2)],'E':[('G3',2)]}
goals={'G1','G2','G3'}
from collections import deque
q=deque([('S',0)]);o=[]
while q:
    n,g=q.popleft();o.append(n)
    if n in goals: break
    q+=[(c,g+w) for c,w in T.get(n,[])]
print('BFS',o,g)
st=[('S',0)];o=[]
while st:
    n,g=st.pop();o.append(n)
    if n in goals: break
    st+=[(c,g+w) for c,w in reversed(T.get(n,[]))]
print('DFS',o,g)
cnt=itertools.count();pq=[(0,next(cnt),'S')];o=[]
while pq:
    g,_,n=heapq.heappop(pq);o.append(n+str(g))
    if n in goals: break
    for c,w in T.get(n,[]): heapq.heappush(pq,(g+w,next(cnt),c))
print('UCS',o)
