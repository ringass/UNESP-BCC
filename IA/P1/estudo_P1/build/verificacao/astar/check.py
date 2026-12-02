from lib import *
def H(st,g=GA):
    s=P(st); print(st,'h1',h1(s,g),'h2',h2(s,g),'h*',hstar(s,g)); 
    for r in h2tab(s,g): print('   ',r)
print('#01'); H('436/1_8/725')
print('#02')
for st in ['2_3/146/758','_13/425/786','413/726/_58','123/_56/478','412/_53/786','_12/453/786']: H(st,GS)
print('#03'); H('123/84_/765')
print('#04'); s=P('813/2_4/765'); H('813/2_4/765')
for m,t in succ(s,'CBED'): print(m,show(t).replace('\n',' / '),h1(t,GA),h2(t,GA))
print('#05'); 
for hh in (h1,h2): best_first(s,GA,hh,'CBED'); print()
print('#06'); e,p,c,n=best_first(P('283/164/7_5'),GA,h1,'CBED'); print(p,c)
print('#08')
for nm,st,g in [('X','8_3/214/765',1),('Y','_23/184/765',5),('Z','134/82_/765',2)]:
    t=P(st); print(nm,g,h1(t,GA),h2(t,GA),'f2',g+h2(t,GA),'f1',g+h1(t,GA))
print('#09-12')
E=[('S','A',3),('S','B',2),('A','D',3),('B','C',4),('C','G',3),('D','G',2),('B','G',9)]
hv={'S':6,'A':5,'B':4,'C':3,'D':2,'G':0}
hs=dijkstra_all(E,'G'); print('h*',hs)
for mode in ['astar','greedy','ucs']:
    print(mode); print(graph_search(E,hv,'S','G',mode))
def chk(hv):
    adm={n:hv[n]<=hs[n] for n in hv}; inc=[(a,b,hv[a],c+hv[b]) for a,b,c in E+[(b,a,c) for a,b,c in E] if hv[a]>c+hv[b]]
    print('adm',adm,'inconsist',inc)
chk(hv)
hv2={'S':6,'A':5,'B':8,'C':3,'D':1,'G':0}; chk(hv2)
print('A* com hv2'); print(graph_search(E,hv2,'S','G','astar'))
hv3=dict(hv); hv3['D']=7; print('A* com h(D)=7'); print(graph_search(E,hv3,'S','G','astar')); chk(hv3)
print('#16'); s=P('123/84_/765'); print(h1(s,GA)+h2(s,GA), hstar(s,GA))
# verify (h1+h2)/2, max admissible over all states
from collections import deque
d={GA:0};q=deque([GA])
while q:
    u=q.popleft()
    for _,v in succ(u):
        if v not in d: d[v]=d[u]+1;q.append(v)
print('estados',len(d), 'max ok',all(max(h1(s,GA),h2(s,GA))<=k for s,k in d.items()),
 'media ok',all((h1(s,GA)+h2(s,GA))/2<=k for s,k in d.items()),'h1+h2 viola',sum(h1(s,GA)+h2(s,GA)>k for s,k in d.items()),
 '2*h1 viola', sum(2*h1(s,GA)>k for s,k in d.items()), 'dom', all(h2(s,GA)>=h1(s,GA) for s in d))
print('#17'); H('523/84_/761')
print('#18'); s=P('_13/824/765'); H('_13/824/765')
for m,t in succ(s,'EDCB'): print(m,show(t).replace('\n',' / '),h1(t,GA),h2(t,GA))
s=P('283/_64/175')
print('canto/borda/centro', len(succ(P('_12/345/678'))),len(succ(P('1_2/345/678'))),len(succ(P('123/4_5/678'))))
