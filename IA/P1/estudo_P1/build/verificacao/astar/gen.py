import json
from lib import *

def grid(st): return show(P(st)).split('\n')
def side(*pairs, w=16):
    labels=[l for l,_ in pairs]; gs=[grid(s) for _,s in pairs]
    out=[''.join(l.ljust(w) for l in labels).rstrip()]
    for r in range(3): out.append(''.join(g[r].ljust(w) for g in gs).rstrip())
    return '\n'.join(out)
OBJ_A='123/8_4/765'; OBJ_S='123/456/78_'
CONV_A=("Convenções: objetivo 1 2 3 / 8 _ 4 / 7 6 5 (objetivo da atividade); a casa vazia (_) NÃO é peça e não entra em h1 nem em h2; "
        "posições em (linha, coluna), começando em (0,0) no canto superior esquerdo.")
Q=[]
def add(**k): k.setdefault('tema','A* e heurísticas'); Q.append(k)

# ---------- as-01
s=P('436/1_8/725'); assert (h1(s,GA),h2(s,GA),hstar(s,GA))==(6,12,20)
tab='\n'.join(f'{p} | {a} | {b} | {d}' for p,a,b,d in h2tab(s,GA))
add(id='as-01',tipo='aberta',dificuldade='facil',
 enunciado="Quebra-cabeça de 8 peças. "+CONV_A+"\n(a) Calcule h1 (número de peças fora da posição).\n(b) Preencha a tabela peça | posição atual | posição objetivo | distância e calcule h2 (distância de Manhattan total).\n(c) Sabendo que a solução ótima deste estado tem 20 movimentos (h* = 20), as duas heurísticas são admissíveis neste estado? Qual está mais próxima do custo real?",
 figura=side(('estado',' 436/1_8/725'.strip()),('objetivo',OBJ_A)),
 resposta="(a) h1 = 6. (b) h2 = 12. (c) Sim, 6 ≤ 20 e 12 ≤ 20; h2 está mais próxima.",
 resolucao="(a) No lugar: 7 (2,0) e 5 (2,2). Fora: 1, 2, 3, 4, 6, 8 -> h1 = 6.\n(b) peça | atual | objetivo | |Δl|+|Δc|\n"+tab+"\nh2 = 1 + 2 + 1 + 3 + 0 + 3 + 0 + 2 = 12.\n(c) 6 ≤ 20 e 12 ≤ 20: nenhuma superestima. h2 ≥ h1 (12 ≥ 6), mais perto de h* = 20.")

# ---------- as-02
s=P('123/5_8/467'); assert (h1(s,GS),h2(s,GS),hstar(s,GS))==(5,8,8)
tab='\n'.join(f'{p} | {a} | {b} | {d}' for p,a,b,d in h2tab(s,GS))
add(id='as-02',tipo='aberta',dificuldade='facil',
 enunciado="Quebra-cabeça de 8 peças com o OBJETIVO DOS SLIDES: 1 2 3 / 4 5 6 / 7 8 _ (vazia no canto inferior direito). A casa vazia não é peça. Posições em (linha, coluna) a partir de (0,0).\n(a) Calcule h1.\n(b) Calcule h2 peça a peça (tabela peça | atual | objetivo | distância).\n(c) Um colega contou também a casa vazia em h1. Que valor ele obteve? Por que isso está errado?",
 figura=side(('estado','123/5_8/467'),('objetivo (slides)',OBJ_S),w=20),
 resposta="(a) h1 = 5. (b) h2 = 8. (c) 6; a vazia não é peça e contá-la pode tornar h não admissível.",
 resolucao="Coordenadas no objetivo dos slides: 1(0,0) 2(0,1) 3(0,2) 4(1,0) 5(1,1) 6(1,2) 7(2,0) 8(2,1).\n(a) No lugar: 1, 2, 3. Fora: 4, 5, 6, 7, 8 -> h1 = 5.\n(b) peça | atual | objetivo | dist\n"+tab+"\nh2 = 0+0+0+1+1+2+2+2 = 8 (neste estado h2 = h* = 8).\n(c) A vazia está em (1,1) e no objetivo fica em (2,2): contaria +1 -> 6. Errado: a vazia não é peça; no artigo, contar a vazia faz h superestimar em estados vizinhos do objetivo (h deixa de ser admissível).")

# ---------- as-03
s=P('123/84_/765'); assert (h1(s,GA),h2(s,GA),hstar(s,GA))==(1,1,1)
add(id='as-03',tipo='multipla',dificuldade='facil',
 enunciado="Objetivo: 1 2 3 / 8 _ 4 / 7 6 5. No estado abaixo falta exatamente 1 movimento para o objetivo (h* = 1). Qual afirmação está correta sobre h1 (peças fora do lugar)?",
 figura=side(('estado','123/84_/765'),('objetivo',OBJ_A)),
 opcoes=["h1 = 2, porque a peça 4 e a casa vazia estão fora do lugar.",
         "h1 = 1; a casa vazia não é peça. Se fosse contada, h1 = 2 > h* = 1 e a heurística deixaria de ser admissível.",
         "h1 = 1 e h2 = 2, porque a peça 4 está a duas casas do seu lugar.",
         "h1 = 0, porque o estado está a um único movimento do objetivo."],
 correta=1,
 resposta="h1 = 1 (só a peça 4 fora); contar a vazia daria 2 > h* = 1.",
 resolucao="Peças fora do lugar: só a 4, que está em (1,1) e deveria estar em (1,2). h1 = 1 = h*.\n(a) conta a vazia: é o 'erro comum' do artigo; daria 2 > 1, superestimando.\n(c) a peça 4 está a 1 casa (|0| + |1|), então h2 = 1.\n(d) confunde h com o número de movimentos que faltam após resolver; h1 conta peças, e há uma fora do lugar.")

# ---------- as-04
s=P('813/2_4/765'); assert (h1(s,GA),h2(s,GA))==(3,4)
rows=[]; vals={}
for m,t in succ(s,'CBED'):
    vals[m]=(h1(t,GA),h2(t,GA)); rows.append(f"{m}: {show(t).replace(chr(10),' / ')} | g=1 | h1={h1(t,GA)} f1={1+h1(t,GA)} | h2={h2(t,GA)} f2={1+h2(t,GA)}")
assert vals=={'C':(3,5),'B':(4,5),'E':(3,3),'D':(4,5)}
add(id='as-04',tipo='aberta',dificuldade='media',
 enunciado="Quebra-cabeça de 8 peças, objetivo 1 2 3 / 8 _ 4 / 7 6 5; a vazia não conta em h. Ações = movimentos da casa vazia, gerados na ordem Cima, Baixo, Esquerda, Direita; custo 1 por movimento. Empate em f: sai primeiro quem entrou antes.\n(a) Calcule h1 e h2 do estado inicial.\n(b) Gere os sucessores do estado inicial, na ordem dada, e preencha a tabela ação | estado | g | h1 | f1 = g + h1 | h2 | f2 = g + h2.\n(c) Qual nó o A* com h1 expande a seguir? E o A* com h2?\n(d) Qual dos dois está no caminho ótimo? O que isso mostra sobre as duas heurísticas?",
 figura=side(('inicial (g = 0)','813/2_4/765'),('objetivo',OBJ_A),w=18),
 resposta="(a) h1 = 3, h2 = 4. (c) h1: C e E empatam com f = 4, sai C (entrou antes); h2: sai E (f = 4, único). (d) E está no caminho ótimo (custo 4): h2, mais informada, desfaz o empate.",
 resolucao="(a) Fora do lugar: 8, 1, 2 -> h1 = 3. Manhattan: 8 (0,0)->(1,0) = 1; 1 (0,1)->(0,0) = 1; 2 (1,0)->(0,1) = 2 -> h2 = 4.\n(b) Vazia no centro: 4 sucessores.\n"+'\n'.join(rows)+"\n(c) f1: C 4, B 5, E 4, D 5 -> empate C/E; C entrou antes -> A* com h1 expande C. f2: C 6, B 6, E 4, D 6 -> A* com h2 expande E.\n(d) De E faltam 3 movimentos (h* = 3), solução total 4. C não está no caminho ótimo: com h1 o A* gasta uma expansão 'perdida'. h2 domina h1 (h2 ≥ h1) e separa melhor os nós.")

# ---------- as-05
for hh,nexp,path in [(h1,5,['n0','n3','n7','n9','n10']),(h2,4,['n0','n3','n5','n7','n8'])]:
    e,p,c,_=best_first(s,GA,hh,'CBED',verbose=False); assert len(e)==nexp and c==4 and p==path,(len(e),c,p)
add(id='as-05',tipo='aberta',dificuldade='dificil',
 enunciado="Mesmo estado inicial da questão anterior (8 1 3 / 2 _ 4 / 7 6 5), objetivo 1 2 3 / 8 _ 4 / 7 6 5. A* em grafo (Abertos e Fechados; estado repetido sem g menor é descartado), movimentos da vazia na ordem Cima, Baixo, Esquerda, Direita, custo 1, teste de objetivo na RETIRADA, empate em f: sai quem entrou antes.\n(a) Simule o A* com h1 até retirar o objetivo. Para cada expansão, escreva o nó retirado com g + h = f e os sucessores gerados.\n(b) Dê a sequência de movimentos da vazia, o custo da solução e o número de nós expandidos.\n(c) Repita só a contagem com h2: quantos nós são expandidos? Compare.",
 figura=side(('inicial','813/2_4/765'),('objetivo',OBJ_A)),
 resposta="(a)/(b) Expandidos (h1): n0, n1(C), n3(E), n7, n9 -> objetivo retirado no 6º passo. Movimentos: E, C, D, B; custo 4; 5 nós expandidos. (c) Com h2: 4 expandidos (n0, E, C, D), mesmo custo 4: h2 domina h1 e evita a expansão de C.",
 resolucao="Passo 1: n0 (0+3=3) -> C: n1 = 8 _ 3/2 1 4/7 6 5 (1+3=4); B: n2 (1+4=5); E: n3 = 8 1 3/_ 2 4/7 6 5 (1+3=4); D: n4 (1+4=5). Abertos: n1(4), n3(4), n2(5), n4(5).\nPasso 2: n1 (1+3=4, empate com n3; entrou antes) -> B: rep. (volta a n0); E: n5 = _ 8 3/2 1 4/7 6 5 (2+3=5); D: n6 = 8 3 _/2 1 4/7 6 5 (2+4=6).\nPasso 3: n3 (1+3=4) -> C: n7 = _ 1 3/8 2 4/7 6 5 (2+2=4); B: n8 = 8 1 3/7 2 4/_ 6 5 (2+4=6); D: rep.\nPasso 4: n7 (2+2=4) -> B: rep.; D: n9 = 1 _ 3/8 2 4/7 6 5 (3+1=4).\nPasso 5: n9 (3+1=4) -> B: n10 = 1 2 3/8 _ 4/7 6 5 (4+0=4); E: rep.; D: n11 = 1 3 _/8 2 4/7 6 5 (4+2=6).\nPasso 6: n10 retirado, h = 0: OBJETIVO.\n(b) Caminho n0 -E-> n3 -C-> n7 -D-> n9 -B-> n10: movimentos E, C, D, B; custo 4; expandidos n0, n1, n3, n7, n9 = 5.\n(c) Com h2: n0 (0+4) -> C 1+5=6, B 1+5=6, E 1+3=4, D 1+5=6; sai E (4) -> C: 2+2=4; ... -> D: 3+1=4 -> B: objetivo 4+0=4. Expandidos: 4 (o caminho). h1 gastou 1 expansão a mais (n1) por causa do empate.")

# ---------- as-06
s=P('283/164/7_5'); e,p,c,_=best_first(s,GA,h1,'CBED',verbose=False)
assert [x[0] for x in e]==['n0','n1','n4','n5','n7','n11'] and c==5 and h1(s,GA)==4
add(id='as-06',tipo='aberta',dificuldade='dificil',
 enunciado="Atividade A* manual. Objetivo 1 2 3 / 8 _ 4 / 7 6 5, heurística h1 (peças fora da posição, a vazia não conta). A* em grafo, movimentos da vazia na ordem Cima, Baixo, Esquerda, Direita (pule os impossíveis e os repetidos), custo 1, teste de objetivo na retirada, empate em f: sai quem entrou antes.\n(a) Calcule h1 do estado inicial.\n(b) Gere os sucessores do inicial com g + h1 = f.\n(c) Continue a simulação: em que ordem os nós são expandidos?\n(d) Em algum momento dois nós empatam com f = 5. Qual sai primeiro e por quê?\n(e) Dê o caminho, o custo e o número de nós expandidos.",
 figura=side(('inicial','283/164/7_5'),('objetivo',OBJ_A)),
 resposta="(a) h1 = 4. (b) C: 1+3=4; E: 1+5=6; D: 1+5=6. (c) n0, n1, n4, n5, n7, n11 e então o objetivo é retirado. (d) n5 (2 8 3/_ 1 4/7 6 5) sai antes de n7 (_ 2 3/1 8 4/7 6 5): ambos f = 5, n5 entrou antes. (e) Vazia: C, C, E, B, D; custo 5; 6 nós expandidos.",
 resolucao="(a) Fora: 2, 8, 1, 6 -> h1 = 4; f = 0 + 4 = 4.\n(b) Vazia em (2,1): Baixo impossível. C: n1 = 2 8 3/1 _ 4/7 6 5 (1+3=4); E: n2 = 2 8 3/1 6 4/_ 7 5 (1+5=6); D: n3 = 2 8 3/1 6 4/7 5 _ (1+5=6).\n(c) n1 (4): C: n4 = 2 _ 3/1 8 4/7 6 5 (2+3=5); B: rep.; E: n5 = 2 8 3/_ 1 4/7 6 5 (2+3=5); D: n6 = 2 8 3/1 4 _/7 6 5 (2+4=6).\nn4 (5): B: rep.; E: n7 = _ 2 3/1 8 4/7 6 5 (3+2=5); D: n8 = 2 3 _/1 8 4/7 6 5 (3+4=7).\nn5 (5): C: n9 = _ 8 3/2 1 4/7 6 5 (3+3=6); B: n10 = 2 8 3/7 1 4/_ 6 5 (3+4=7); D: rep.\nn7 (5): B: n11 = 1 2 3/_ 8 4/7 6 5 (4+1=5); D: rep.\nn11 (5): C: rep.; B: n12 = 1 2 3/7 8 4/_ 6 5 (5+2=7); D: n13 = 1 2 3/8 _ 4/7 6 5 (5+0=5).\nn13 retirado: objetivo.\n(d) n5 foi inserido no passo 2 e n7 no passo 3; empate em f -> sai o mais antigo (n5). É uma expansão fora do caminho.\n(e) n0 -> n1 -> n4 -> n7 -> n11 -> n13; custo 5; expandidos n0, n1, n4, n5, n7, n11 = 6.")

# ---------- as-07
fr={'P':(3,4),'Q':(1,7),'R':(5,1),'T':(2,3)}
f={k:g+h for k,(g,h) in fr.items()}
assert min(fr,key=lambda k:fr[k][0])=='Q' and min(fr,key=lambda k:fr[k][1])=='R' and min(f,key=f.get)=='T' and sorted(f.values())==[5,6,7,8]
add(id='as-07',tipo='aberta',dificuldade='facil',
 enunciado="A fronteira (Abertos) contém quatro nós, com os valores (g, h) abaixo.\n(a) Calcule f = g + h de cada nó.\n(b) Qual nó é expandido a seguir pela busca de custo uniforme? E pela gulosa? E pelo A*?\n(c) Justifique em uma linha por que o A* não escolhe o nó que a gulosa escolhe.",
 figura="nó | g | h\nP  | 3 | 4\nQ  | 1 | 7\nR  | 5 | 1\nT  | 2 | 3",
 resposta="(a) P 7, Q 8, R 6, T 5. (b) Custo uniforme: Q; gulosa: R; A*: T. (c) R parece perto (h = 1), mas já custou 5: f = 6 > 5.",
 resolucao="Custo uniforme ordena por g: menor g é Q (1).\nGulosa ordena por h: menor h é R (1).\nA* ordena por f = g + h: P 3+4=7, Q 1+7=8, R 5+1=6, T 2+3=5 -> T.\nCada algoritmo é a mesma 'melhor escolha' com uma f diferente.")

# ---------- as-08
X,Y,Z=P('8_3/214/765'),P('_23/184/765'),P('134/82_/765')
assert [(h1(t,GA),h2(t,GA)) for t in (X,Y,Z)]==[(3,5),(2,2),(3,3)]
add(id='as-08',tipo='aberta',dificuldade='media',
 enunciado="Durante uma busca no quebra-cabeça de 8 peças (objetivo 1 2 3 / 8 _ 4 / 7 6 5; vazia não conta em h), a fronteira contém os três nós abaixo, com o custo g já pago indicado.\n(a) Calcule h2 (Manhattan) de cada nó.\n(b) Qual nó a busca gulosa com h2 expande? E o A* com h2? Mostre g + h2 = f.\n(c) Calcule também h1 e diga qual nó o A* com h1 expandiria.",
 figura="X (g = 1)       Y (g = 5)       Z (g = 2)\n8 _ 3           _ 2 3           1 3 4\n2 1 4           1 8 4           8 2 _\n7 6 5           7 6 5           7 6 5",
 resposta="(a) h2: X 5, Y 2, Z 3. (b) Gulosa: Y (h2 = 2); A*: Z (2 + 3 = 5; X = 6, Y = 7). (c) h1: X 3, Y 2, Z 3; A* com h1: X (1 + 3 = 4).",
 resolucao="(a) X: 8 (0,0)->(1,0) 1; 1 (1,1)->(0,0) 2; 2 (1,0)->(0,1) 2 -> 5.\nY: 1 (1,0)->(0,0) 1; 8 (1,1)->(1,0) 1 -> 2.\nZ: 3 (0,1)->(0,2) 1; 4 (0,2)->(1,2) 1; 2 (1,1)->(0,1) 1 -> 3.\n(b) Gulosa (f = h2): X 5, Y 2, Z 3 -> Y, que parece mais perto mas já custou 5.\nA* (f = g + h2): X 1+5=6, Y 5+2=7, Z 2+3=5 -> Z.\n(c) h1: X 3 (8, 1, 2), Y 2 (1, 8), Z 3 (3, 4, 2). f1: X 4, Y 7, Z 5 -> A* com h1 escolhe X. Heurísticas diferentes podem mudar a ordem; com h2 (mais informada), X fica com f maior.")

# ---------- graph
E=[('S','A',3),('S','B',2),('A','D',3),('B','C',4),('C','G',3),('D','G',2),('B','G',9)]
hv={'S':6,'A':5,'B':4,'C':3,'D':2,'G':0}
GF=("Arestas (estradas de mão dupla) com custo:\n"
    "aresta | custo\nS - A  | 3\nS - B  | 2\nA - D  | 3\nD - G  | 2\nB - C  | 4\nC - G  | 3\nB - G  | 9\n\n"
    "Vizinhos: S{A,B}  A{S,D}  B{S,C,G}  C{B,G}  D{A,G}  G{B,C,D}\n")
HT=lambda h: "nó | "+"  ".join(h.keys())+"\nh  | "+"  ".join(str(v) for v in h.values())
o,p,c=graph_search(E,hv,'S','G','astar',verbose=False); assert [x[0] for x in o]==['S','B','A','D'] and p==['S','A','D','G'] and c==8
add(id='as-09',tipo='aberta',dificuldade='media',
 enunciado="Grafo com custos nas arestas (estradas de mão dupla) e heurística h dada na tabela. Partida S, objetivo G. A* em grafo: Abertos ordenada por f = g + h; teste de objetivo na RETIRADA; se um nó em Abertos for alcançado com g menor, atualize-o (caso 2.2); empate: sai quem entrou antes.\n(a) Simule o A*: para cada passo, escreva o nó retirado (g + h = f) e Abertos depois da expansão.\n(b) Em que passo G entra em Abertos pela primeira vez, e com que f? Por que a busca não para ali?\n(c) Dê o caminho devolvido e o seu custo.",
 figura=GF+"\n"+HT(hv),
 resposta="(a) Ordem de expansão: S, B, A, D; então G é retirado. (b) G entra ao expandir B, com f = 11 + 0 = 11; não para porque o teste é na retirada e há nós com f menor (A 8). (c) S -> A -> D -> G, custo 8.",
 resolucao="Passo 1: S (0+6=6) -> A (3+5=8), B (2+4=6). Abertos: B(6), A(8).\nPasso 2: B (2+4=6) -> C (6+3=9), G (11+0=11); S já em Fechados. Abertos: A(8), C(9), G(11).\nPasso 3: A (3+5=8) -> D (6+2=8). Abertos: D(8), C(9), G(11).\nPasso 4: D (6+2=8) -> G: novo g = 8 < 11 -> atualiza G (caso 2.2), f = 8. Abertos: G(8), C(9).\nPasso 5: G retirado (f = 8): objetivo.\nCaminho S -> A -> D -> G = 3 + 3 + 2 = 8 (ótimo; o caminho por B-C custa 9 e por B-G, 11).\n(b) Se parássemos na geração, devolveríamos S -> B -> G com custo 11.")

o,p,c=graph_search(E,hv,'S','G','greedy',verbose=False); assert [x[0] for x in o]==['S','B'] and p==['S','B','G'] and c==11
o,p,c=graph_search(E,hv,'S','G','ucs',verbose=False); assert [x[0] for x in o]==['S','B','A','C','D'] and c==8
add(id='as-10',tipo='aberta',dificuldade='media',
 enunciado="Mesmo grafo e mesma heurística da questão anterior (partida S, objetivo G). Teste de objetivo na retirada; empate: sai quem entrou antes; nós já gerados não são gerados de novo pela gulosa.\n(a) Simule a busca GULOSA (f = h). Qual caminho ela devolve e com que custo?\n(b) Simule a busca de CUSTO UNIFORME (f = g). Em que ordem expande os nós, e qual o custo encontrado?\n(c) Compare com o A* (4 expansões, custo 8): qual é ótimo e qual expande menos?",
 figura=GF+"\n"+HT(hv),
 resposta="(a) Gulosa: expande S, B; devolve S -> B -> G, custo 11 (não ótimo). (b) Custo uniforme: S, B, A, C, D, depois retira G; custo 8. (c) A* e custo uniforme acham 8 (ótimo); o A* expande 4 nós, o custo uniforme 5 e a gulosa 2, mas errada.",
 resolucao="(a) S (h 6) -> A (5), B (4). Sai B (h = 4) -> C (3), G (0). Sai G (h = 0): objetivo. Caminho S-B-G = 2 + 9 = 11. A gulosa só olhou h e ignorou a aresta cara B-G.\n(b) S (0) -> B 2, A 3. B (2) -> C 6, G 11. A (3) -> D 6. C (6, empate com D, entrou antes) -> G: 6+3 = 9 < 11, atualiza. D (6) -> G: 6+2 = 8 < 9, atualiza. G (8) retirado. Custo 8.\n(c) Gulosa: rápida, não ótima. Custo uniforme: ótimo, sem h, 5 expansões. A*: ótimo com h admissível/consistente e só 4 expansões (não precisa expandir C, f = 9 > 8).")

# ---------- as-11
hs=dijkstra_all(E,'G'); assert hs=={'G':0,'C':3,'D':2,'B':7,'A':5,'S':8}
hv2={'S':6,'A':5,'B':8,'C':3,'D':1,'G':0}
inc=[(a,b) for a,b,cc in E+[(b,a,cc) for a,b,cc in E] if hv2[a]>cc+hv2[b]]
assert sorted(inc)==[('A','D'),('B','C')] and [n for n in hv2 if hv2[n]>hs[n]]==['B']
hv2b=dict(hv2); hv2b['B']=4
assert [n for n in hv2b if hv2b[n]>hs[n]]==[] and [(a,b) for a,b,cc in E+[(b,a,cc) for a,b,cc in E] if hv2b[a]>cc+hv2b[b]]==[('A','D')]
add(id='as-11',tipo='aberta',dificuldade='dificil',
 enunciado="Mesmo grafo das questões anteriores (objetivo G), mas agora com a heurística h' da tabela.\n(a) Calcule h*(n), o custo real do caminho ótimo de cada nó até G.\n(b) h' é admissível? Indique o(s) nó(s) que violam 0 ≤ h'(n) ≤ h*(n).\n(c) h' é consistente? Indique as arestas (n -> n') em que h'(n) > c(n, n') + h'(n').\n(d) Se corrigirmos só h'(B) para 4, a heurística passa a ser admissível? E consistente?",
 figura=GF+"\n"+HT(hv2),
 resposta="(a) h*: S 8, A 5, B 7, C 3, D 2, G 0. (b) Não: h'(B) = 8 > 7. (c) Não: A -> D (5 > 3 + 1 = 4) e B -> C (8 > 4 + 3 = 7). (d) Admissível sim; consistente não (A -> D continua violando).",
 resolucao="(a) De trás para frente: G 0; D = 2 (D-G); C = 3 (C-G); A = 3 + 2 = 5 (A-D-G); B = min(9, 4+3) = 7; S = min(3+5, 2+7) = 8.\n(b) Compare h' com h*: S 6≤8, A 5≤5, B 8>7 (superestima!), C 3≤3, D 1≤2, G 0. Não admissível por causa de B.\n(c) Teste h'(n) ≤ c + h'(n') nas duas direções de cada aresta: A->D: 5 ≤ 3+1 = 4? Não. B->C: 8 ≤ 4+3 = 7? Não. Demais ok (ex.: B->S: 8 ≤ 2+6 = 8; S->B: 6 ≤ 2+8).\n(d) Com h'(B) = 4: todos h' ≤ h* -> admissível. Mas A->D ainda dá 5 > 4: não consistente. É o exemplo de que admissível não implica consistente (consistente => admissível, não o contrário). Note que D, sozinho, respeita h' ≤ h*, mas 'despenca' 4 unidades numa aresta de custo 3.")

# ---------- as-12
hv3=dict(hv); hv3['D']=7
o,p,c=graph_search(E,hv3,'S','G','astar',verbose=False); assert [x[0] for x in o]==['S','B','A','C'] and p==['S','B','C','G'] and c==9
add(id='as-12',tipo='aberta',dificuldade='dificil',
 enunciado="No mesmo grafo, use a heurística original (S 6, A 5, B 4, C 3, D 2, G 0), mas troque APENAS h(D) de 2 para 7. A* em grafo, teste na retirada, empate: sai quem entrou antes.\n(a) Simule o A* e dê a ordem de expansão.\n(b) Qual caminho é devolvido e com que custo? É ótimo?\n(c) Explique em uma linha o que deu errado.",
 figura=GF+"\n"+HT(hv3),
 resposta="(a) S, B, A, C; G é retirado com f = 9. (b) S -> B -> C -> G, custo 9; não é ótimo (ótimo = 8 por S-A-D-G). (c) h(D) = 7 > h*(D) = 2: h deixou de ser admissível e 'escondeu' o caminho bom.",
 resolucao="S (0+6=6) -> B (2+4=6), A (3+5=8).\nB (6) -> C (6+3=9), G (11+0=11).\nA (8) -> D (6+7=13).\nC (9) -> G: 6+3 = 9 < 11 -> atualiza G, f = 9.\nG (9) sai antes de D (13): devolve S-B-C-G, custo 9.\nCom h(D) = 2, D teria f = 8 e seria expandido antes de C, levando ao custo 8. A garantia de otimalidade do A* exige h admissível (e consistente, em grafo).")

# ---------- as-13..16 multipla
add(id='as-13',tipo='multipla',dificuldade='media',
 enunciado="Sobre as heurísticas h1 (peças fora do lugar) e h2 (Manhattan) no quebra-cabeça de 8 peças, qual afirmação está correta?",
 figura="",
 opcoes=["h1 domina h2, porque é mais simples de calcular e expande menos nós.",
         "h2 domina h1: ambas são admissíveis e h2(n) ≥ h1(n) para todo n; com h2 o A* expande menos nós (ou no máximo o mesmo).",
         "h2 domina h1 porque h2 superestima o custo real, o que acelera a busca.",
         "Nenhuma domina a outra, pois em alguns estados h1 > h2."],
 correta=1,
 resposta="h2 domina h1 (ambas admissíveis e h2 ≥ h1 em todo estado).",
 resolucao="Dominância (slides): se h1 e h2 são admissíveis e h2(n) ≥ h1(n) para todo n, h2 domina h1: é mais informada, fica mais perto do custo real e o A* expande menos nós.\nh2 ≥ h1 sempre: cada peça fora do lugar soma 1 em h1 e pelo menos 1 em h2 (verificado nos 181.440 estados).\n(a) inverte. (c) h2 é admissível, não superestima. (d) h1 > h2 nunca acontece. Números da atividade: Exp. 2 -> 5759 nós gerados com h1 e 452 com h2, ambos com g = 20.")
add(id='as-14',tipo='multipla',dificuldade='media',
 enunciado="A regra do quebra-cabeça é: 'uma peça pode se mover do quadrado X para o quadrado Y se X for adjacente a Y E Y estiver vazio'. Removendo condições obtemos problemas relaxados. Qual associação está correta?",
 figura="",
 opcoes=["Removendo 'Y vazio' (basta X adjacente a Y) obtém-se h1; removendo as duas condições obtém-se h2.",
         "Removendo 'Y vazio' (basta X adjacente a Y) obtém-se h2 (Manhattan); removendo as duas condições obtém-se h1 (peças fora do lugar).",
         "Removendo 'X adjacente a Y' (basta Y vazio) obtém-se h2; problemas relaxados geram heurísticas que podem superestimar.",
         "Problemas relaxados só servem para provar que h1 e h2 são consistentes, não admissíveis."],
 correta=1,
 resposta="(a) X adjacente a Y -> h2; (c) sem condição -> h1. Ambas admissíveis.",
 resolucao="Slides: de (a) 'peça vai de X para Y se X adjacente a Y' (atravessa outras peças) deriva-se h2: cada peça anda sozinha até o destino, |Δl| + |Δc| passos.\nDe (c) 'peça vai de X para Y' sem condição deriva-se h1: cada peça fora do lugar chega em 1 passo.\nA solução exata do problema relaxado é admissível para o original: tirar restrições só deixa mais fácil, nunca mais caro. (c) remove mais restrições que (a), por isso h1 ≤ h2.")
add(id='as-15',tipo='multipla',dificuldade='media',
 enunciado="Segundo os slides do Prof. André, qual afirmação sobre as garantias do A* está correta?",
 figura="",
 opcoes=["O A* é sempre ótimo, qualquer que seja a heurística h.",
         "Em busca em árvore o A* é ótimo com h admissível; em busca em grafo, a otimalidade é garantida com h consistente (ou reabrindo estados ao achar caminho melhor). O custo uniforme é o A* com h = 0.",
         "Em busca em grafo basta h admissível, e toda heurística admissível é consistente.",
         "A busca gulosa é ótima sempre que h for admissível, pois f = h."],
 correta=1,
 resposta="Árvore: admissível; grafo: consistente (ou reabrir); custo uniforme = A* com h = 0.",
 resolucao="Slide 'Garantias do A*': completo com fator de ramificação finito e custos positivos; árvore -> ótimo com h admissível; grafo -> ótimo com h consistente, ou reabrindo estados (caso 2.3); custo uniforme = A* com h(n) = 0.\n(a) Falso: com h superestimando, o A* pode devolver caminho caro (artigo: h(C) = 6 -> custo 10).\n(c) Inverte: consistente => admissível, mas não o contrário (h(B) = 1 no mapa do artigo).\n(d) A gulosa não é ótima nem completa, mesmo com h admissível (mapa de rotas: devolve custo 10 em vez de 7).")
s=P('123/84_/765'); assert h1(s,GA)+h2(s,GA)==2 and hstar(s,GA)==1
add(id='as-16',tipo='multipla',dificuldade='dificil',
 enunciado="Sabendo que h1 e h2 são admissíveis no quebra-cabeça de 8 peças (objetivo 1 2 3 / 8 _ 4 / 7 6 5), qual das heurísticas abaixo NÃO é admissível?",
 figura=side(('estado-teste','123/84_/765'),('objetivo',OBJ_A)),
 opcoes=["h(n) = max(h1(n), h2(n))",
         "h(n) = (h1(n) + h2(n)) / 2",
         "h(n) = h1(n) + h2(n)",
         "h(n) = 0"],
 correta=2,
 resposta="h1 + h2 (no estado-teste vale 2, mas h* = 1).",
 resolucao="No estado-teste só a peça 4 está fora, a 1 casa: h1 = 1, h2 = 1, h* = 1.\nh1 + h2 = 2 > 1 = h*: superestima -> não admissível (contraexemplo basta).\nmax(h1, h2) = h2 ≤ h*; (h1 + h2)/2 ≤ h2 ≤ h*; h = 0 ≤ h* (vira custo uniforme). Todas admissíveis.")

# ---------- as-17
s=P('523/84_/716'); assert (h1(s,GA),h2(s,GA),hstar(s,GA))==(4,9,19)
tab='\n'.join(f'{p} | {a} | {b} | {d}' for p,a,b,d in h2tab(s,GA))
add(id='as-17',tipo='aberta',dificuldade='media',
 enunciado="Objetivo 1 2 3 / 8 _ 4 / 7 6 5. Um aluno calculou, para o estado abaixo, h1 = 5 e h2 = 5. Sua conta de h2 foi: peça 5 -> 2, peça 4 -> 0, peça 1 -> 2, peça 6 -> 0, vazia -> 1.\n(a) Aponte os dois erros do aluno.\n(b) Calcule os valores corretos de h1 e h2 (tabela peça | atual | objetivo | distância).\n(c) Sabendo que h* = 19, confirme que os valores corretos são admissíveis.",
 figura=side(('estado','523/84_/716'),('objetivo',OBJ_A)),
 resposta="(a) Contou a casa vazia (em h1 e h2) e, em h2, somou só as linhas (esqueceu |Δcoluna|). (b) h1 = 4, h2 = 9. (c) 4 ≤ 19 e 9 ≤ 19.",
 resolucao="(a) Erro 1: a vazia não é peça (h1 = 5 inclui a vazia; o '+1' da vazia em h2 também). Erro 2: Manhattan é |Δl| + |Δc|; o aluno usou só |Δl|.\n(b) Fora do lugar: 5, 4, 1, 6 -> h1 = 4.\npeça | atual | objetivo | dist\n"+tab+"\nh2 = 4 + 1 + 3 + 1 = 9.\n(c) 4 ≤ 19 e 9 ≤ 19; h2 ≥ h1, como esperado pela dominância.")

# ---------- as-18
s=P('2_3/184/765'); assert (h1(s,GA),h2(s,GA))==(3,3)
sc=[(m,t,h1(t,GA),h2(t,GA)) for m,t in succ(s,'EDCB')]
assert [(m,a,b) for m,_,a,b in sc]==[('E',2,2),('D',4,4),('B',3,4)]
add(id='as-18',tipo='aberta',dificuldade='facil',
 enunciado="Quebra-cabeça de 8 peças, objetivo 1 2 3 / 8 _ 4 / 7 6 5; a vazia não conta em h. Ações = movimentos da vazia na ordem do artigo: E (esquerda), D (direita), S (superior/cima), I (inferior/baixo); custo 1.\n(a) Quantos sucessores tem um estado com a vazia no canto? Na borda? No centro?\n(b) Gere os sucessores do estado abaixo (g = 0), na ordem E, D, S, I, e preencha ação | estado | g | h2 | f = g + h2.\n(c) Qual sucessor o A* com h2 expande a seguir?",
 figura=side(('estado (g = 0)','2_3/184/765'),('objetivo',OBJ_A),w=18),
 resposta="(a) Canto 2, borda 3, centro 4 (b = 4). (b) E: _ 2 3/1 8 4/7 6 5, 1+2=3; D: 2 3 _/1 8 4/7 6 5, 1+4=5; S: impossível; I: 2 8 3/1 _ 4/7 6 5, 1+4=5. (c) E (f = 3).",
 resolucao="(a) Canto: 2 vizinhos; borda: 3; centro: 4. Média nas 9 posições: 24/9 ≈ 2,67.\n(b) Estado inicial: h2 = 3 (2: 1, 1: 1, 8: 1). Vazia em (0,1): S (subir) é impossível.\nE: _ 2 3/1 8 4/7 6 5 -> 2 (0,1) ok, 1 (1,0)->(0,0) 1, 8 (1,1)->(1,0) 1 -> h2 = 2; f = 1 + 2 = 3.\nD: 2 3 _/1 8 4/7 6 5 -> 2: 1, 3 (0,1)->(0,2): 1, 1: 1, 8: 1 -> h2 = 4; f = 5.\nI: 2 8 3/1 _ 4/7 6 5 -> 2: 1, 8 (0,1)->(1,0): 2, 1: 1 -> h2 = 4; f = 5.\n(c) Menor f: E (3). Daí faltam 2 movimentos (h* = 2): h2 é exata aqui.")

# validações finais
assert 14<=len(Q)<=18
for q in Q:
    assert q['tipo'] in ('multipla','aberta') and q['dificuldade'] in ('facil','media','dificil')
    if q['tipo']=='multipla': assert len(q['opcoes'])==4 and 0<=q['correta']<4
    else: assert 'opcoes' not in q
json.dump(Q,open('/home/ringas/faculdade/UNESP-BCC/IA/P1/estudo_P1/03_astar_questoes.json','w'),ensure_ascii=False,indent=1)
print('ok',len(Q),sum(q['tipo']=='multipla' for q in Q))
