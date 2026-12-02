import json, io, contextlib, ab
def check(spec, root, best, pruned):
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf): r=ab.run(spec)
    out=buf.getvalue()
    assert r.mm==root, (r.mm,root)
    b=[c.name for c in r.ch if c.mm==r.mm][0]; assert b==best,(b,best)
    line=[l for l in out.splitlines() if l.startswith("visitadas")][0]
    got=line.split("podadas ")[1]
    exp=str([p for p in pruned])
    assert got==exp,(got,exp)
NOTE="Convenções: raiz é MAX; os níveis alternam MAX/MIN; filhos visitados da esquerda para a direita; folhas = utilidades para MAX; alfa-beta começa com α = −∞ e β = +∞ e corta quando α ≥ β (inclusive igualdade); em empate na raiz, MAX escolhe o filho mais à esquerda."
F2_3 = """                     A (MAX)
          a1/          |a2          \\a3
        B (MIN)      C (MIN)      D (MIN)
       /  |  \\      /  |  \\      /  |  \\
     {0:>2} {1:>3} {2:>3}  {3:>2} {4:>3} {5:>3}  {6:>2} {7:>3} {8:>3}
     L1  L2  L3   L4  L5  L6   L7  L8  L9"""
F3_2 = """                        A (MAX)
                /                    \\
            B (MIN)                 C (MIN)
           /       \\               /       \\
       D (MAX)   E (MAX)       F (MAX)   G (MAX)
        /  \\      /  \\          /  \\      /  \\
      {0:>2}  {1:>2}   {2:>2}  {3:>2}       {4:>2}  {5:>2}   {6:>2}  {7:>2}
      L1  L2   L3  L4       L5  L6   L7  L8"""
def place(base, cols, vals):
    vrow=[' ']*60; lrow=[' ']*60
    for i,(c,x) in enumerate(zip(cols,vals)):
        for row,t in ((vrow,str(x)),(lrow,'L%d'%(i+1))):
            st=c-(len(t)-1)//2 if not t.startswith('-') else c-1
            for k,ch in enumerate(t): row[st+k]=ch
    lines=base.split("\n")[:-2]
    return "\n".join(lines+[''.join(vrow).rstrip(),''.join(lrow).rstrip()])
def cols_of(line): return [i for i,ch in enumerate(line) if ch in '/|\\']
def f23(v):
    b=F2_3; return place(b, cols_of(b.split("\n")[3]), v)
def f32(v):
    b=F3_2; return place(b, cols_of(b.split("\n")[5]), v)
Q=[]
def add(**k):
    d={"id":k["id"],"tema":"Busca adversarial","tipo":k["tipo"],"dificuldade":k["dif"],
       "enunciado":k["enun"],"figura":k.get("fig","")}
    if k["tipo"]=="multipla": d["opcoes"]=k["op"]; d["correta"]=k["c"]
    d["resposta"]=k["resp"]; d["resolucao"]=k["res"]; Q.append(d)

PERG3="Pede-se:\n(a) o valor minimax de cada nó interno;\n(b) a jogada escolhida pela raiz;\n(c) as folhas podadas pela alfa-beta, com os valores de α e β no momento de cada corte e a justificativa."

# ---------- ABERTAS ----------
v=[5,3,9,2,8,7,6,1,4]; check([v[0:3],v[3:6],v[6:9]],3,'B',['L5(8)','L6(7)','L9(4)'])
add(id="mm-01",tipo="aberta",dif="facil",fig=f23(v),
 enun="Considere a árvore de jogo da figura: a raiz A é de MAX, e B, C e D são de MIN. As folhas L1..L9 têm as utilidades indicadas.\n"+NOTE+"\n"+PERG3,
 resp="(a) B=3, C=2, D=1, A=3. (b) a1 (ir para B). (c) Podadas: L5(8), L6(7) [corte em C com α=3, β=2] e L9(4) [corte em D com α=3, β=1]. São 6 folhas avaliadas e 3 podadas.",
 res="Minimax: B=min(5,3,9)=3; C=min(2,8,7)=2; D=min(6,1,4)=1; A=max(3,2,1)=3, via a1.\nAlfa-beta:\n1) B recebe α=−∞, β=+∞. L1=5 dá β=5; L2=3 dá β=3; L3=9 não muda. B=3 e, na raiz, α=3.\n2) C recebe α=3, β=+∞. L4=2 dá β=2. α=3 ≥ β=2: CORTE. C vale no máximo 2, e MAX já garante 3 por B; L5 e L6 são podadas.\n3) D recebe α=3, β=+∞. L7=6 dá β=6 (6>3, segue). L8=1 dá β=1. α=3 ≥ β=1: CORTE, L9 podada (D ≤ 1 < 3).\n4) Raiz = 3, o mesmo valor do minimax. Folhas avaliadas: L1, L2, L3, L4, L7, L8.")

v=[2,7,4,8,6,9,5,3,10]; check([v[0:3],v[3:6],v[6:9]],6,'C',['L8(3)','L9(10)'])
add(id="mm-02",tipo="aberta",dif="facil",fig=f23(v),
 enun="Árvore MAX (A) e MIN (B, C, D), com 9 folhas.\n"+NOTE+"\n"+PERG3+"\n(d) Quantas folhas são avaliadas?",
 resp="(a) B=2, C=6, D=3, A=6. (b) a2 (C). (c) Só L8(3) e L9(10), num corte em D com α=6, β=5. Em C não há poda. (d) 7 folhas.",
 res="Minimax: B=min(2,7,4)=2; C=min(8,6,9)=6; D=min(5,3,10)=3; A=max(2,6,3)=6, via a2.\nAlfa-beta:\n1) B: β cai para 2, e B=2. Na raiz, α=2.\n2) C recebe α=2. L4=8 dá β=8; L5=6 dá β=6; L6=9 não muda. β nunca chegou a ≤ 2, então não há corte. C=6 e, na raiz, α=max(2,6)=6.\n3) D recebe α=6, β=+∞. L7=5 dá β=5. α=6 ≥ β=5: CORTE. D vale ≤ 5 e MAX já garante 6 por C, então L8 e L9 são podadas.\n4) Raiz=6. Pegadinha: o valor real de D é 3, mas a alfa-beta só sabe que D ≤ 5, e isso basta.")

v=[3,5,6,9,1,2,0,-1]; check([[v[0:2],v[2:4]],[v[4:6],v[6:8]]],5,'B',['L4(9)','L7(0)','L8(-1)'])
add(id="mm-03",tipo="aberta",dif="media",fig=f32(v),
 enun="Árvore de profundidade 3: A é MAX, B e C são MIN, e D, E, F, G são MAX. As folhas L1..L8 têm as utilidades indicadas.\n"+NOTE+"\n"+PERG3,
 resp="(a) D=5, E=9, F=2, G=0, B=5, C=0, A=5. (b) Ir para B. (c) L4(9) é podada por um corte no nó MAX E (α=6, β=5); L7(0) e L8(−1), ou seja, a subárvore G inteira, por um corte no nó MIN C (α=5, β=2).",
 res="Minimax: D=max(3,5)=5; E=max(6,9)=9; F=max(1,2)=2; G=max(0,−1)=0; B=min(5,9)=5; C=min(2,0)=0; A=max(5,0)=5, via B.\nAlfa-beta:\n1) D(−∞,+∞): L1=3 dá α=3; L2=5 dá α=5. D=5, e em B β=5.\n2) E recebe α=−∞, β=5. L3=6 dá α=6. α=6 ≥ β=5: CORTE em nó MAX. E vale ≥ 6, e MIN em B já tem 5 garantido por D, então nunca escolheria E. L4 é podada.\n3) B=5, e na raiz α=5.\n4) C recebe (5,+∞) e F recebe (5,+∞). L5=1 e L6=2 não superam α. F=2, e em C β=2.\n5) Em C, α=5 ≥ β=2: CORTE. C vale ≤ 2 < 5, então G inteiro (L7, L8) é podado.\n6) Raiz=5. Folhas avaliadas: L1, L2, L3, L5, L6.")

v=[2,8,5,1,4,3,6,7]; check([[v[0:2],v[2:4]],[v[4:6],v[6:8]]],5,'B',['L7(6)','L8(7)'])
add(id="mm-04",tipo="aberta",dif="media",fig=f32(v),
 enun="Árvore de profundidade 3 (A: MAX; B, C: MIN; D, E, F, G: MAX).\n"+NOTE+"\n"+PERG3,
 resp="(a) D=8, E=5, F=4, G=7, B=5, C=4, A=5. (b) Ir para B. (c) Só L7(6) e L8(7) (a subárvore G), num corte em C com α=5, β=4. Não há corte dentro de B.",
 res="Minimax: D=max(2,8)=8; E=max(5,1)=5; F=max(4,3)=4; G=max(6,7)=7; B=min(8,5)=5; C=min(4,7)=4; A=max(5,4)=5.\nAlfa-beta:\n1) D: L1=2 dá α=2; L2=8 dá α=8. D=8, e em B β=8.\n2) E recebe (−∞, 8). L3=5 dá α=5 (5<8, sem corte). L4=1 não muda. E=5, e em B β=5. B=5, e na raiz α=5.\n3) C recebe (5,+∞) e F recebe (5,+∞). L5=4 e L6=3 não superam α=5. F=4, e em C β=4.\n4) Em C, α=5 ≥ β=4: CORTE. C vale ≤ 4 e MAX já garante 5 por B, então a subárvore G (L7=6, L8=7) não é visitada.\n5) Pegadinha: G tem as folhas 6 e 7, maiores que 5, mas quem decide em C é MIN, que já tem 4 disponível.")

v=[5,6,7,4,3,9,2,8]; check([[v[0:2],v[2:4]],[v[4:6],v[6:8]]],8,'C',['L4(4)'])
add(id="mm-05",tipo="aberta",dif="media",fig=f32(v),
 enun="Árvore de profundidade 3 (A: MAX; B, C: MIN; D, E, F, G: MAX).\n"+NOTE+"\n"+PERG3,
 resp="(a) D=6, E=7, F=9, G=8, B=6, C=8, A=8. (b) Ir para C. (c) Só L4(4), num corte no nó MAX E com α=7, β=6. O ramo C é explorado inteiro.",
 res="Minimax: D=max(5,6)=6; E=max(7,4)=7; F=max(3,9)=9; G=max(2,8)=8; B=min(6,7)=6; C=min(9,8)=8; A=max(6,8)=8, via C.\nAlfa-beta:\n1) D=6, e em B β=6.\n2) E recebe (−∞, 6). L3=7 dá α=7 ≥ β=6: CORTE. E ≥ 7, e MIN em B prefere os 6 de D. L4 é podada.\n3) B=6, e na raiz α=6.\n4) C(6,+∞), F(6,+∞): L5=3 não muda α; L6=9 dá α=9. F=9, e em C β=9 (9>6, segue).\n5) G recebe (6, 9). L7=2 não muda; L8=8 dá α=8 (8<9, sem corte). G=8, e em C β=8. C=8.\n6) Raiz: α=max(6,8)=8. A jogada é C. Folhas avaliadas: 7.")

v=[4,7,5,6,4,9,8,3,4]; check([v[0:3],v[3:6],v[6:9]],4,'B',['L6(9)','L9(4)'])
add(id="mm-06",tipo="aberta",dif="media",fig=f23(v),
 enun="Árvore MAX (A) e MIN (B, C, D).\n"+NOTE+"\n"+PERG3+"\n(d) Há empate entre filhos da raiz? Qual jogada é escolhida?",
 resp="(a) B=4, C=4, D=3, A=4. (b) a1 (B), pela regra de empate (B e C valem 4). (c) L6(9), num corte em C com α=4, β=4 (igualdade); L9(4), num corte em D com α=4, β=3.",
 res="Minimax: B=min(4,7,5)=4; C=min(6,4,9)=4; D=min(8,3,4)=3; A=max(4,4,3)=4. B e C empatam, e pela convenção MAX fica com o mais à esquerda, a1.\nAlfa-beta:\n1) B=4, e na raiz α=4.\n2) C recebe (4,+∞). L4=6 dá β=6 (segue). L5=4 dá β=4. α=4 ≥ β=4: CORTE (a igualdade basta). C ≤ 4 não pode superar os 4 que MAX já tem, então L6 é podada.\n3) D recebe (4,+∞). L7=8 dá β=8; L8=3 dá β=3. α=4 ≥ 3: CORTE, e L9 é podada.\n4) Raiz=4. Folhas avaliadas: 7.")

va=[1,2,3,4,5,6,7,8,9]; vb=[7,8,9,4,5,6,1,2,3]
check([va[0:3],va[3:6],va[6:9]],7,'D',[]); check([vb[0:3],vb[3:6],vb[6:9]],7,'B',['L5(5)','L6(6)','L8(2)','L9(3)'])
add(id="mm-07",tipo="aberta",dif="media",fig="Ordem (I):\n"+f23(va)+"\n\nOrdem (II): os mesmos ramos, com a raiz visitando primeiro o ramo de folhas 7,8,9:\n"+f23(vb),
 enun="As duas árvores representam o mesmo jogo, com os filhos da raiz em ordens diferentes. A: MAX; B, C, D: MIN.\n"+NOTE+"\n(a) Qual é o valor da raiz em cada ordem?\n(b) Quantas e quais folhas a alfa-beta poda em cada ordem?\n(c) Que conclusão geral isso ilustra?",
 resp="(a) 7 nas duas ordens. (b) Ordem I: nenhuma poda (9 avaliadas). Ordem II: 4 podadas (L5=5, L6=6, L8=2, L9=3), 5 avaliadas. (c) A poda depende da ordenação: o melhor filho primeiro maximiza os cortes, e o valor da raiz não muda.",
 res="Ordem I: B=1, e α=1. C: 4, 5, 6 são todos > 1, então não há corte; C=4 e α=4. D: 7, 8, 9 são todos > 4; D=7 e α=7. Raiz 7 via D, sem poda: é o pior caso, com o melhor ramo por último.\nOrdem II: B=min(7,8,9)=7, e α=7. C: L4=4 dá β=4 ≤ α=7, então há CORTE e L5, L6 são podadas. D: L7=1 dá β=1 ≤ 7, então há CORTE e L8, L9 são podadas. Raiz 7 via B.\nConclusão: com a melhor jogada examinada primeiro, α fica alto cedo e corta mais. Com ordenação perfeita o custo cai de O(b^m) para O(b^{m/2}).")

v=[0,1,0,-1,1,1,1,0,-1]; check([v[0:3],v[3:6],v[6:9]],0,'B',['L5(1)','L6(1)','L9(-1)'])
add(id="mm-08",tipo="aberta",dif="media",fig=f23(v).replace("   L1","   L1"),
 enun="Final de uma partida de jogo da velha: X (MAX) tem 3 jogadas a1, a2, a3; O (MIN) responde, e as folhas são estados terminais com Utility(s, MAX) ∈ {+1, 0, −1}.\n"+NOTE+"\n"+PERG3+"\n(d) Qual é o resultado da partida com jogo perfeito?",
 resp="(a) B=0, C=−1, D=−1, A=0. (b) a1. (c) L5(1) e L6(1), num corte em C com α=0, β=−1; L9(−1), num corte em D com α=0, β=0. (d) Empate (0).",
 res="Minimax: B=min(0,1,0)=0; C=min(−1,1,1)=−1; D=min(1,0,−1)=−1; A=max(0,−1,−1)=0, via a1.\nAlfa-beta:\n1) B=0, e na raiz α=0.\n2) C(0,+∞): L4=−1 dá β=−1. α=0 ≥ −1: CORTE. O vence em C se quiser, então L5 e L6 são podadas.\n3) D(0,+∞): L7=1 dá β=1 (segue). L8=0 dá β=0. α=0 ≥ β=0: CORTE (igualdade), e L9 é podada. D ≤ 0 não melhora os 0 de B.\n4) Raiz=0: X garante pelo menos o empate jogando a1. O valor real de D é −1, mas não era preciso saber.")

v=[3,8,6,2,9,1,4,5,2,7,10,0]; check([[v[0:2],v[2:4],v[4:6]],[v[6:8],v[8:10],v[10:12]]],6,'B',['L6(1)','L9(2)','L10(7)','L11(10)','L12(0)'])
fig9 = """                              A (MAX)
                 /                                \\
             B (MIN)                            C (MIN)
       /        |        \\                /        |        \\
   D (MAX)   E (MAX)   F (MAX)        G (MAX)   H (MAX)   I (MAX)
    /  \\      /  \\      /  \\           /  \\      /  \\      /  \\
   3    8    6    2    9    1         4    5    2    7    10   0
   L1  L2   L3   L4   L5   L6        L7   L8   L9  L10  L11  L12"""
add(id="mm-09",tipo="aberta",dif="dificil",fig=fig9,
 enun="Árvore de profundidade 3: A (MAX) tem 2 filhos MIN (B, C); cada nó MIN tem 3 filhos MAX; cada nó MAX tem 2 folhas.\n"+NOTE+"\n"+PERG3+"\n(d) Quantas folhas são avaliadas?",
 resp="(a) D=8, E=6, F=9, G=5, H=7, I=10, B=6, C=5, A=6. (b) Ir para B. (c) L6(1), num corte no nó MAX F com α=9, β=6; L9, L10, L11, L12 (subárvores H e I), num corte no nó MIN C com α=6, β=5. (d) 7 folhas.",
 res="Minimax: D=8, E=6, F=9, G=5, H=7, I=10; B=min(8,6,9)=6; C=min(5,7,10)=5; A=max(6,5)=6.\nAlfa-beta:\n1) D(−∞,+∞): 3 e depois 8 dão D=8; em B, β=8.\n2) E(−∞,8): L3=6 dá α=6 (<8); L4=2 não muda. E=6; em B, β=6.\n3) F(−∞,6): L5=9 dá α=9 ≥ β=6: CORTE em nó MAX. F ≥ 9, e MIN em B já tem 6, então L6 é podada. B=6, e na raiz α=6.\n4) C(6,+∞), G(6,+∞): L7=4 e L8=5 não superam 6. G=5; em C, β=5.\n5) Em C, α=6 ≥ β=5: CORTE. C ≤ 5 < 6, então H e I inteiros (L9..L12) são podados.\n6) Raiz=6. Avaliadas: L1, L2, L3, L4, L5, L7, L8 (7 de 12).")

v=[5,6,7,4,3,9,10,1]; check([[v[0:2],v[2:4]],[v[4:6],v[6:8]]],9,'C',['L4(4)','L8(1)'])
add(id="mm-10",tipo="aberta",dif="dificil",fig=f32(v),
 enun="Árvore de profundidade 3 (A: MAX; B, C: MIN; D, E, F, G: MAX).\n"+NOTE+"\n"+PERG3+"\n(d) No momento em que o nó G começa a ser explorado, quais são os valores de α e β que ele recebe, e de onde vem cada um?",
 resp="(a) D=6, E=7, F=9, G=10, B=6, C=9, A=9. (b) Ir para C. (c) L4(4), num corte em E com α=7, β=6; L8(1), num corte em G com α=10, β=9. (d) G recebe α=6 (vindo da raiz, garantido por B) e β=9 (vindo de C, garantido por F).",
 res="Minimax: D=6, E=7, F=9, G=10; B=min(6,7)=6; C=min(9,10)=9; A=max(6,9)=9.\nAlfa-beta:\n1) D=6; em B, β=6. E(−∞,6): L3=7 dá α=7 ≥ 6: CORTE, e L4 é podada. B=6, e na raiz α=6.\n2) C(6,+∞), F(6,+∞): L5=3 não muda; L6=9 dá α=9. F=9; em C, β=9.\n3) G recebe (α=6, β=9). L7=10 dá α=10 ≥ β=9: CORTE. G ≥ 10, mas MIN em C já tem 9 por F, então L8 é podada.\n4) C=9 e na raiz α=max(6,9)=9. A jogada é C.\nObservação: α desce da raiz até G (passando por C) e β desce de C; os dois limites valem para toda a subárvore.")

add(id="mm-11",tipo="aberta",dif="facil",fig="",
 enun="Um jogo tem fator de ramificação b = 3 e a busca vai até a profundidade m = 4 (a raiz está no nível 0).\n(a) Quantas folhas tem a árvore completa?\n(b) Quantos nós tem a árvore no total?\n(c) Qual é a complexidade de tempo do Minimax e qual a da alfa-beta com ordenação perfeita? Quantas folhas, em ordem de grandeza, a alfa-beta ideal examinaria?\n(d) Qual é a complexidade de memória do Minimax?",
 resp="(a) 81. (b) 121. (c) O(b^m) e O(b^{m/2}), cerca de 3^2 = 9 em ordem de grandeza. (d) O(b·m).",
 res="(a) b^m = 3^4 = 81 folhas.\n(b) 1 + 3 + 9 + 27 + 81 = (3^5 − 1)/(3 − 1) = 242/2 = 121 nós.\n(c) O minimax examina tudo, O(b^m). A alfa-beta com a melhor jogada sempre primeiro faz O(b^{m/2}) = 3^2 = 9; o fator efetivo é √b, e no mesmo tempo dá para buscar cerca de duas vezes mais fundo. Com ordem aleatória, ≈ O(b^{3m/4}).\n(d) É uma busca em profundidade que guarda só o caminho atual: O(b·m), ou O(m) se os filhos forem gerados um por vez.")

# ---------- MULTIPLA ----------
add(id="mm-12",tipo="multipla",dif="facil",
 enun="Na poda alfa-beta, o que representa o valor α?",
 op=["O melhor valor que MIN já tem garantido no caminho atual; começa em +∞ e só desce.",
     "O melhor valor que MAX já tem garantido no caminho atual; começa em −∞ e só sobe.",
     "A maior folha encontrada até agora na árvore inteira.",
     "A média das utilidades das folhas já visitadas, usada como estimativa."],c=1,
 resp="B: α é o \"pelo menos\" de MAX; começa em −∞, só sobe e é atualizado em nós MAX.",
 res="α = melhor valor garantido para MAX no caminho atual. β (alternativa A) é o análogo para MIN. A alternativa C confunde α com a maior folha, mas o que conta é o valor garantido de um ramo. A alternativa D é falsa: a alfa-beta não é heurística nem usa médias.")

add(id="mm-13",tipo="multipla",dif="facil",
 enun="Um nó MIN recebe α = 5 e β = +∞. Seus filhos (folhas), da esquerda para a direita, valem 7, 5, 2. Segundo a regra do material (corte quando α ≥ β), o que acontece?",
 op=["Nenhuma folha é podada, pois o corte exige β < α estritamente.",
     "Após a folha 7, as folhas 5 e 2 são podadas.",
     "Após a folha 5, β = 5 e α = 5 ≥ β = 5: a folha 2 é podada.",
     "Só a folha 7 é podada, por ser maior que α."],c=2,
 resp="C: na folha 5, β=5 e α=5 ≥ 5, então a folha 2 é podada (o corte vale na igualdade).",
 res="Folha 7: β=min(+∞,7)=7, e 5 ≥ 7 é falso, segue. Folha 5: β=5, e α=5 ≥ β=5 é verdadeiro, CORTE. O nó vale no máximo 5, o que não melhora o 5 que MAX já tem. A folha 2 não é examinada. O material corta com α ≥ β; o código do lab usa v <= alfa, que também inclui a igualdade.")

add(id="mm-14",tipo="multipla",dif="facil",
 enun="Com ordenação perfeita dos movimentos (melhor jogada sempre examinada primeiro), a complexidade de tempo da alfa-beta passa a ser:",
 op=["O(b·m)","O(b^m), igual ao Minimax","O(b^{m/2})","O(b^{3m/4})"],c=2,
 resp="C: O(b^{m/2}). O fator de ramificação efetivo vira √b, e no mesmo tempo a busca vai cerca de duas vezes mais fundo.",
 res="O(b^m) é o Minimax (e a alfa-beta no pior caso, quando a ordem não ajuda). O(b^{3m/4}) é o caso de ordem aleatória. O(b·m) é a memória do Minimax. Ordenação perfeita dá O(b^{m/2}); no xadrez, b efetivo ≈ 6 em vez de 35.")

add(id="mm-15",tipo="multipla",dif="facil",
 enun="Sobre o resultado da poda alfa-beta comparado ao do Minimax puro na mesma árvore, é correto afirmar:",
 op=["A alfa-beta é uma heurística: costuma achar a mesma jogada, mas pode errar.",
     "A alfa-beta devolve exatamente o mesmo valor na raiz e a mesma decisão; só deixa de examinar ramos que provadamente não mudam a escolha.",
     "A alfa-beta devolve o mesmo valor apenas se a ordenação dos filhos for perfeita.",
     "A alfa-beta sempre poda o mesmo número de folhas, independentemente da ordem."],c=1,
 resp="B: a poda não é aproximação e preserva o valor e a jogada da raiz.",
 res="O corte só ocorre quando α ≥ β prova que o ramo não pode mudar a decisão de quem está acima. A ordenação afeta apenas quanto se poda (C e D estão erradas), nunca o valor. Erro 2 do slide: cortar sem essa comprovação pode eliminar a jogada ótima, mas isso é poda malfeita.")

v=[3,12,8,2,4,6,2,5,14]; check([v[0:3],v[3:6],v[6:9]],3,'B',['L5(4)','L6(6)','L8(5)','L9(14)'])
add(id="mm-16",tipo="multipla",dif="media",fig=f23(v),
 enun="Árvore canônica do livro, mas com os filhos de D reordenados (2, 5, 14). A é MAX; B, C e D são MIN.\n"+NOTE+"\nQuais folhas a alfa-beta poda?",
 op=["L5 e L6 apenas (4 e 6).",
     "L5, L6, L8 e L9 (4, 6, 5 e 14).",
     "L8 e L9 apenas (5 e 14).",
     "Nenhuma: com a folha 14 presente, D precisa ser explorado inteiro."],c=1,
 resp="B: L5, L6 (corte em C com α=3, β=2) e L8, L9 (corte em D com α=3, β=2). A raiz continua 3, via a1.",
 res="B=min(3,12,8)=3, e α=3. C: L4=2 dá β=2 ≤ 3, CORTE, e L5 e L6 são podadas. D: L7=2 dá β=2 ≤ α=3, CORTE, e L8 e L9 são podadas. Raiz=3 via a1, com 5 de 9 folhas avaliadas. Na ordem original (14,5,2), D não teria poda, porque β só cairia abaixo de α na última folha. A ordem importa; o valor, não muda.")

json.dump(Q, open("/home/ringas/faculdade/UNESP-BCC/IA/P1/estudo_P1/04_adversarial_questoes.json","w"), ensure_ascii=False, indent=2)
print(len(Q),"questões OK")
