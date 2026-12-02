from fractions import Fraction as Fr
from itertools import product, combinations
def dec(bits,a,b):
    n=len(bits); i=int(bits,2); return i, a+i*(b-a)/(2**n-1)
def roleta(fs, rs):
    s=sum(fs); p=[f/s for f in fs]; ac=[]; t=0
    for q in p: t+=q; ac.append(round(t,6))
    sel=[next(i for i,c in enumerate(ac) if r<=c) for r in rs]
    return s,[round(q,4) for q in p],ac,sel
def cx(p,q,k): return p[:k]+q[k:], q[:k]+p[k:]
def mut(c,pos): c=list(c); [c.__setitem__(j-1,'1' if c[j-1]=='0' else '0') for j in pos]; return ''.join(c)
print("== MD exemplo: x in [-5,10], 4 bits, f=x^2")
pop={'A':'1100','B':'1010','C':'0000','D':'0110'}
fs=[]
for k,c in pop.items():
    i,x=dec(c,-5,10); fs.append(x*x); print(k,c,i,x,x*x)
print(roleta(fs,[0.20,0.60,0.81,0.45]))
f1,f2=cx(pop['A'],pop['B'],2); f3,f4=cx(pop['C'],pop['A'],2); print(f1,f2,f3,f4)
f2m=mut(f2,[4]); f4m=mut(f4,[4]); new=[f1,f2m,f3,f4m]
nf=[dec(c,-5,10)[1]**2 for c in new]; print(new,[dec(c,-5,10) for c in new],nf,sum(nf),sum(nf)/4)
print("== ga-06: [-1,2] 4 bits, f=x^2+1")
for c in ['0101','1010','0111','1100']:
    i,x=dec(c,-1,2); print(c,i,round(x,4),round(x*x+1,4))
print("== ga-07: x1 [0,7], x2 [-2,1.5], 3 bits each, f=x1-x2^2")
for c in ['101110','011010','110100']:
    i1,x1=dec(c[:3],0,7); i2,x2=dec(c[3:],-2,1.5); print(c,i1,x1,i2,x2,x1-x2**2)
print("erro 2^b:", -2+6*3.5/8)
print("== ga-08"); print(roleta([12,30,6,24,8],[0.10,0.55,0.62,0.95]))
print("== ga-09"); print(roleta([f+4 for f in [-2,6,2,10]],[0.05,0.40,0.37,0.80]))
print("== ga-10"); print(cx('10110011','01001110',5), cx('11100001','00011110',3))
print("== ga-11: [0,6.2] 5 bits f=x(7-x)")
for c in ['01101',mut('01101',[1,5])]:
    i,x=dec(c,0,6.2); print(c,i,round(x,4),round(x*(7-x),4))
W=[3,2,1,6,4,5,7]; V=[10,7,4,13,8,12,17]; CAP=16
def mo(c):
    it=[i+1 for i,b in enumerate(c) if b=='1']; w=sum(W[i-1] for i in it); v=sum(V[i-1] for i in it)
    return it,w,v,(v if w<=CAP else 0),max(0,w-CAP)
print("== ga-12/13")
for c in ['1010010','0011001','1100101','0101011','1111001']: print(c,mo(c))
print(cx('1010010','1100101',4),[mo(c) for c in cx('1010010','1100101',4)])
for lam in [1,3,4]:
    print(lam,[-mo(c)[2]+lam*mo(c)[4] for c in ['1010010','0011001','1100101','0101011','1111001']])
print("sinal errado lam=4",[-mo(c)[2]-4*mo(c)[4] for c in ['1010010','0011001','1100101','0101011','1111001']])
print("== ga-14: [0,7.5] 4 bits f=x(8-x)")
pop=['1010','0010','1000','1100']
fs=[dec(c,0,7.5)[1]*(8-dec(c,0,7.5)[1]) for c in pop]; print([dec(c,0,7.5) for c in pop],fs,sum(fs)/4)
print(roleta(fs,[0.25,0.81,0.70,0.40]))
f1,f2=cx(pop[0],pop[3],2); f3,f4=cx(pop[2],pop[1],2); print(f1,f2,f3,f4)
new=[f1,mut(f2,[3]),f3,mut(f4,[2])]; nf=[dec(c,0,7.5)[1]*(8-dec(c,0,7.5)[1]) for c in new]
print(new,[dec(c,0,7.5) for c in new],nf,sum(nf),sum(nf)/4)
print("== ga-15")
pop=['1010101','0010011','0110001','1001011']; fs=[mo(c)[3] for c in pop]; print([mo(c) for c in pop],sum(fs))
print(roleta(fs,[0.50,0.20,0.85,0.60]))
f1,f2=cx(pop[1],pop[0],3); f3,f4=cx(pop[2],pop[1],3); print(f1,f2,f3,f4,[mo(c) for c in [f1,f2,f3,f4]])
f1m=mut(f1,[2]); f4m=mut(f4,[1]); print(f1m,mo(f1m),f4m,mo(f4m))
best=max((mo(''.join(b)) for b in product('01',repeat=7)),key=lambda t:t[3]); print("otimo",best)
print([''.join(b) for b in product('01',repeat=7) if mo(''.join(b))[3]==best[3]])
print("== ga-16 permutacao")
def decp(P):
    acc=0; out=[]; log=[]
    for it in P:
        if acc+W[it-1]<=CAP: acc+=W[it-1]; out.append(it); log.append((it,'poe',acc))
        else: log.append((it,'pula',acc+W[it-1]))
    return sorted(out),acc,sum(V[i-1] for i in out),log
def ox(P1,P2,a,b):
    seg=P1[a-1:b]; rest=[x for x in P2 if x not in seg]; ch=[None]*len(P1); ch[a-1:b]=seg
    it=iter(rest); return [x if x is not None else next(it) for x in ch]
P1=[6,2,7,1,4,3,5]; P2=[3,5,1,7,6,2,4]
print(decp(P1)); print(decp(P2)); ch=ox(P1,P2,3,5); print(ch,decp(ch)); print("1ponto",P1[:3]+P2[3:])
print("== extras")
ch2=ch[:]; ch2[1],ch2[5]=ch2[5],ch2[1]; print(ch2,decp(ch2))
print("sem mutacao ga-15", (16+7+15+0)/4)
print("ga-16 nova", [36,43,40,39], sum([36,43,40,39])/4)
print("autoteste", dec('1010',0,3), 2**15, roleta([10,20,30,40],[0.35]), cx('111000','010101',2))
print("slides 110 em x2", dec('110',1,10), "111 errado", 1+7*9/8)
import json
Q=json.load(open('/home/ringas/faculdade/UNESP-BCC/IA/P1/estudo_P1/05_ag_questoes.json'))
for q in Q:
    assert set(q)>= {"id","tema","tipo","dificuldade","enunciado","resposta","resolucao"}
    assert q["tipo"] in ("multipla","aberta") and q["dificuldade"] in ("facil","media","dificil")
    if q["tipo"]=="multipla": assert len(q["opcoes"])==4 and 0<=q["correta"]<4
    else: assert "opcoes" not in q
from collections import Counter
print(len(Q), Counter(q["tipo"] for q in Q), Counter(q["dificuldade"] for q in Q), "JSON OK")
