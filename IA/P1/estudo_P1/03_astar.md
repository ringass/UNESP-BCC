# A* e heurísticas (P1, 2,0 pontos)

> **O que cai** (orientações do Prof. Clayton): "Calcular heurísticas no quebra-cabeça de 8 peças
> (peças fora do lugar e distância de Manhattan), gerar estados, usar f = g + h, comparar A* com a
> busca gulosa; entender admissibilidade e dominância." Cobrado **com as convenções do Prof. André**
> (slides de busca + atividade do quebra-cabeça). As convenções (ordem dos movimentos, desempate,
> teste do objetivo) vêm **escritas no enunciado**: leia antes de começar.
>
> Formato esperado: tabela `peça | posição atual | posição objetivo | distância`, tabela
> `nó | g | h | f`, ordem de expansão, caminho e custo. Sempre escreva as três parcelas **g + h = f**.

Fontes: `artigo_buscas.pdf` (seções 5 a 7 e "Erros comuns"), `slides-busca-handout.pdf` (slides
35 a 67), atividade A* (experimentos 1 e 2) e atividade A* manual. Todas as contas abaixo foram
conferidas com um script.

---

## 1. Convenções do material (decore)

| Item | Convenção |
|---|---|
| Objetivo da atividade e do artigo | `1 2 3 / 8 _ 4 / 7 6 5` (vazia no **centro**) |
| Objetivo dos slides (h1 = 6, h2 = 14) | `1 2 3 / 4 5 6 / 7 8 _` (vazia no canto inferior direito) |
| Casa vazia em h1 e h2 | **NÃO conta.** A vazia não é peça. |
| Ação | é o movimento **da casa vazia** (não da peça) |
| Ordem dos movimentos | artigo: **E, D, S, I** (esquerda, direita, superior, inferior); atividade/notebook: **cima, baixo, esquerda, direita**. Na prova: use a ordem do enunciado. |
| Custo | 1 por movimento, então **g = profundidade** |
| Teste de objetivo | na **retirada** de Abertos (não na geração) |
| Desempate em f | sai primeiro **quem entrou antes** em Abertos (FIFO) |
| Repetidos | A* em grafo: Abertos (fronteira) + Fechados (explorados); estado repetido sem g menor é descartado (caso 2.4) |
| Coordenadas | (linha, coluna), começando em 0 no canto superior esquerdo |

---

## 2. Busca informada: tudo é "melhor escolha" com uma f diferente

A busca informada usa conhecimento do problema por meio de **h(n)**: estimativa do custo de n até o
objetivo. Abordagem geral: **busca pela melhor escolha**: expande o nó da fronteira com **menor f**.

| Algoritmo | f(n) | Olha para |
|---|---|---|
| Custo uniforme | g(n) | só o que já foi pago |
| **Gulosa** | **h(n)** | só o que (estima-se que) falta |
| **A\*** | **g(n) + h(n)** | custo total estimado do caminho que passa por n |

- **g(n)**: custo do caminho do inicial até n (no quebra-cabeça, a profundidade).
- **h(n)**: palpite calculado **só a partir do estado**; não depende do caminho. Para o objetivo, h = 0.
- **h\*(n)**: custo real ótimo de n até o objetivo (desconhecido; se soubéssemos, não buscaríamos).

### Gulosa (f = h)
- Expande o que **parece** mais perto do objetivo.
- **Não é completa** (pode ficar em laço: Iasi → Neamt → Iasi ...), **não é ótima**, guarda todos os nós.
- Suscetível a **falsos inícios** (Iasi → Fagaras: a heurística manda para Neamt, beco sem saída).

### A\* (f = g + h)
- h guia para estados promissores; **g impede que persista num caminho infrutífero**.
- **Ótimo** com h admissível (árvore) ou consistente (grafo); custo uniforme = A\* com h = 0.
- Nenhum algoritmo ótimo garante expandir menos nós que o A\* (com a mesma h).

### Pseudocódigo do Prof. André (resumido)

```
g(inicial) = 0;  f(inicial) = h(inicial)
ABERTOS = {inicial} (fila de prioridade por menor f);  FECHADOS = {}
enquanto ABERTOS não vazia:
    atual = remove menor f
    se atual é objetivo: retorna caminho (pelos pais)      <- teste na RETIRADA
    FECHADOS += atual
    para cada sucessor: novo_g = g(atual) + custo
        2.1 não está em ABERTOS nem FECHADOS -> pai, g, f = novo_g + h; insere
        2.2 em ABERTOS e novo_g < g      -> atualiza pai, g, f
        2.3 em FECHADOS e novo_g < g     -> atualiza e reabre (volta a ABERTOS)
        2.4 caso contrário               -> descarta
FALHA
```

---

## 3. As duas heurísticas do quebra-cabeça

- **h1(n)** = número de peças fora da posição (vazia não conta).
- **h2(n)** = distância de Manhattan total = soma, para cada peça, de **|Δlinha| + |Δcoluna|**
  entre a posição atual e a posição no objetivo (vazia não conta).

### Receita (faça sempre assim na prova)

1. Escreva as coordenadas do **objetivo** de cada peça (uma vez só por questão).
2. h1: percorra as peças 1 a 8 e conte as que estão em casa errada.
3. h2: preencha a tabela peça | está em | deveria | |Δl| + |Δc|; some a coluna.
4. Confira: **h2 ≥ h1** sempre (toda peça fora do lugar dá pelo menos 1 em h2).

Coordenadas no objetivo da atividade `1 2 3 / 8 _ 4 / 7 6 5`:

```
1:(0,0)  2:(0,1)  3:(0,2)
8:(1,0)  _:(1,1)  4:(1,2)
7:(2,0)  6:(2,1)  5:(2,2)
```

### Exemplo resolvido 1 (artigo, Figura 1)

```
estado          objetivo
1 3 _           1 2 3
8 2 5           8 _ 4
7 4 6           7 6 5
```

h1: no lugar 1, 8, 7; fora 3, 2, 5, 4, 6 → **h1 = 5**.

| peça | está em | deveria | dist. |
|---|---|---|---|
| 1 | (0,0) | (0,0) | 0 |
| 2 | (1,1) | (0,1) | 1 |
| 3 | (0,1) | (0,2) | 1 |
| 4 | (2,1) | (1,2) | 1 + 1 = 2 |
| 5 | (1,2) | (2,2) | 1 |
| 6 | (2,2) | (2,1) | 1 |
| 7 | (2,0) | (2,0) | 0 |
| 8 | (1,0) | (1,0) | 0 |

**h2 = 6.** A solução ótima tem 6 movimentos (h\* = 6): h2 acerta em cheio, h1 fica 1 abaixo.

### Exemplo resolvido 2 (slides, objetivo `1 2 3 / 4 5 6 / 7 8 _`)

```
estado          objetivo (slides)
7 2 4           1 2 3
5 _ 6           4 5 6
8 3 1           7 8 _
```

h1 = 6 (só 2 e 6 no lugar). h2 = 4 + 0 + 3 + 3 + 1 + 0 + 2 + 1 = **14** (peças 1 a 8, nessa ordem).
Ex.: peça 1 em (2,2) deveria em (0,0): 2 + 2 = 4; peça 3 em (2,1) deveria em (0,2): 2 + 1 = 3.

---

## 4. Gerar sucessores (mover a vazia)

- Vazia no **canto**: 2 sucessores; na **borda**: 3; no **centro**: 4. b = 4 (máximo);
  média sobre as 9 posições = 24/9 ≈ 2,67.
- Mover a vazia "para cima" = a peça de cima desce para a casa vazia.
- Gere **na ordem do enunciado** e pule o movimento impossível (fora do tabuleiro).
- Em busca em grafo, o filho igual ao avô (desfazer o movimento) é **repetido** → descartado.

Exemplo, ordem E, D, S, I, a partir do inicial do artigo (vazia no canto superior direito):

```
n0 (g=0)        E: n1 (g=1)     I: n2 (g=1)
1 3 _           1 _ 3           1 3 5
8 2 5           8 2 5           8 2 _
7 4 6           7 4 6           7 4 6
h1=5 h2=6       h1=4 h2=5       h1=5 h2=7
```

(D e S são impossíveis: a vazia está na coluna 2 e na linha 0.)

---

## 5. Exemplo resolvido 3: A* manual da atividade (h1, ordem cima, baixo, esquerda, direita)

```
inicial         objetivo
2 8 3           1 2 3
1 6 4           8 _ 4
7 _ 5           7 6 5
```

h1(inicial) = 4 (fora: 2, 8, 1, 6). Expansões (busca em grafo, empate FIFO, teste na retirada):

| passo | retirado | g + h1 = f | sucessores (ação: g + h1 = f) | Abertos depois |
|---|---|---|---|---|
| 1 | n0 | 0+4=4 | C: n1 1+3=4; E: n2 1+5=6; D: n3 1+5=6 | n1(4), n2(6), n3(6) |
| 2 | n1 `2 8 3/1 _ 4/7 6 5` | 1+3=4 | C: n4 2+3=5; B: rep; E: n5 2+3=5; D: n6 2+4=6 | n4(5), n5(5), n2, n3, n6 (6) |
| 3 | n4 `2 _ 3/1 8 4/7 6 5` | 2+3=5 | B: rep; E: n7 3+2=5; D: n8 3+4=7 | n5(5), n7(5), ... |
| 4 | n5 `2 8 3/_ 1 4/7 6 5` | 2+3=5 | C: n9 3+3=6; B: n10 3+4=7; D: rep | n7(5), ... |
| 5 | n7 `_ 2 3/1 8 4/7 6 5` | 3+2=5 | B: n11 4+1=5; D: rep | n11(5), ... |
| 6 | n11 `1 2 3/_ 8 4/7 6 5` | 4+1=5 | C: rep; B: n12 5+2=7; D: n13 5+0=5 | n13(5), ... |
| 7 | n13 = objetivo | 5+0=5 | **para** (retirado) | |

- No passo 4, n5 e n7 empatam com f = 5: sai **n5**, que entrou antes (expansão "perdida").
- Resultado: caminho n0 → n1 → n4 → n7 → n11 → n13, movimentos da vazia **C, C, E, B, D**,
  **custo 5**, **6 nós expandidos** (n0, n1, n4, n5, n7, n11). Igual à resolução da atividade.

---

## 6. Exemplo resolvido 4: A* do artigo (h1 × h2, ordem E, D, S, I)

Inicial `1 3 _ / 8 2 5 / 7 4 6`. Primeiras expansões com **h1**:

| passo | retirado | g + h1 = f | sucessores | Abertos depois |
|---|---|---|---|---|
| 1 | n0 | 0+5=5 | E: n1 1+4=5; I: n2 1+5=6 | n1(5), n2(6) |
| 2 | n1 | 1+4=5 | E: n3 2+5=7; D: rep; I: n4 2+3=5 | n4(5), n2(6), n3(7) |
| 3 | n4 `1 2 3/8 _ 5/7 4 6` | 2+3=5 | E: n5 3+4=7; D: n6 3+3=6; S: rep; I: n7 3+3=6 | n2, n6, n7 (6), n3, n5 (7) |
| 4 | n2 (empate f = 6, entrou antes) | 1+5=6 | ... | ... |

Com h1: **8 expansões**, custo 6. Com h2, no passo 3: n5 = 3+5 = 8, **n6 = 3+5 = 8**, n7 = 3+3 = 6 →
o empate some e o A\* expande **só os 6 nós do caminho**. Mesma solução (custo 6): ações E, I, I, D, S, E.

| Busca (botão de dica do artigo) | expandidos | custo |
|---|---|---|
| Largura / custo uniforme | 69 | 6 |
| Gulosa h1 / h2 | 7 / 6 | 6 / 6 |
| A\* h1 | 8 | 6 |
| A\* h2 | 6 | 6 |

Atividade (nós **gerados**): Exp. 1 → h1 17, h2 13 (g = 6); Exp. 2 → h1 5759, h2 452 (g = 20).

---

## 7. Gulosa × A\*: a gulosa não é ótima

Mapa de rotas do artigo (arestas de mão dupla): S–A 5, A–G 5, S–B 2, B–C 3, C–G 2.
h: S = 6, A = 3, B = 4, C = 2, G = 0. Ótimo: S → B → C → G, custo 7.

```
Gulosa (f = h)                          A* (f = g + h)
S(6)  -> [A(3), B(4)]                   S(0+6=6) -> [B(2+4=6), A(5+3=8)]
A(3)  -> [G(0), B(4)]                   B(6)     -> [C(5+2=7), A(8)]
G(0)  objetivo: S-A-G, custo 10 (ERRADO) C(7)     -> [G(7+0=7), A(8)]
                                        G(7)     objetivo: S-B-C-G, custo 7
```

A gulosa nunca olhou o custo 5 das arestas S–A e A–G. O A\* expande 3 nós (S, B, C); o custo
uniforme, 4. Quiz rápido do artigo: fronteira P = (g 2, h 4), Q = (3, 2), R = (1, 5), T = (5, 1) →
custo uniforme R (menor g), gulosa T (menor h), A\* Q (f = 5).

---

## 8. Admissibilidade, consistência, otimalidade

- **Admissível**: 0 ≤ h(n) ≤ h\*(n) para todo n. Nunca superestima (é **otimista**). Ex.: linha reta ≤ estrada.
- **Duas noções** (não confunda): heurística admissível (propriedade de h) × **algoritmo** admissível
  (acha solução de custo mínimo sempre que existe; propriedade do algoritmo).
- Luger/Mantovani: melhor escolha com f = g + h é o **algoritmo A**; com h ≤ h\*, vira **A\***.
- **Consistente** (monotônica): h(n) ≤ c(n, n') + h(n') para toda aresta (desigualdade triangular).
  **Consistente ⇒ admissível**; o contrário nem sempre (ex.: h(B) = 1 no mapa: 6 > 2 + 1 em S → B).
- **Otimalidade do A\***: árvore → basta **admissível**; grafo → **consistente** (ou reabrindo estados, caso 2.3).
- **Completo**: fator de ramificação finito e custos positivos.

Por que h1 e h2 são admissíveis?
- h1: cada peça fora do lugar precisa se mover **pelo menos uma vez**.
- h2: cada movimento move **uma** peça **uma** casa → reduz Manhattan em no máximo 1.
- Ambas também são consistentes (um movimento muda h em no máximo 1, e custa 1).

Como **julgar** uma tabela de h num grafo: (1) calcule h\* de cada nó (menor custo até G, de trás
para frente); (2) admissível se h ≤ h\* em **todos**; (3) consistente se, em toda aresta (nos dois
sentidos), h(n) ≤ c + h(n'). Um nó com h > h\* pode fazer o A\* devolver caminho caro (artigo:
h(C) = 6 > h\*(C) = 2 → A\* devolve S → A → G, custo 10).

---

## 9. Dominância e problemas relaxados

- Se h1 e h2 são admissíveis e **h2(n) ≥ h1(n) para todo n**, então **h2 domina h1**: mais informada,
  mais próxima do custo real, **o A\* expande menos nós**.
- Médias nos 181.440 estados: h1 = 7,11; h2 = 14,67; h\* = 21,50.
- d = 20 (média de nós expandidos): largura 47.033; A\* h1 3.434; A\* h2 385.

**Problemas relaxados** (regra: peça vai de X para Y se X é adjacente a Y **e** Y está vazio):

| relaxamento | o que sobra | heurística |
|---|---|---|
| (a) X adjacente a Y | peça "atravessa" outras | **h2** (Manhattan) |
| (b) Y vazio | peça "salta" | (outra, não usada) |
| (c) sem condição | cada peça vai em 1 passo | **h1** (fora do lugar) |

Custo exato do relaxado ⇒ heurística **admissível** (menos restrições, nunca mais caro). (c) remove
mais restrições que (a), por isso h1 ≤ h2. Extra (Mantovani): h3 = 2 × nº de inversões diretas.

---

## 10. Pegadinhas

1. **Contar a vazia** em h1/h2. Em `1 2 3 / 8 4 _ / 7 6 5` falta 1 movimento; contando a vazia, h1 = 2 > h\* → deixa de ser admissível.
2. **Manhattan é |Δl| + |Δc|**, não só linhas nem "1 se fora" (isso é h1). Peça no canto oposto = 4.
3. **Objetivo errado**: atividade/artigo (vazia no centro) ≠ slides (vazia no canto). Leia o enunciado.
4. **Ordenar Abertos por h ou por g no A\***: por h é gulosa; por g, custo uniforme.
5. **Parar ao gerar o objetivo**: o A\* só para quando o objetivo é **retirado**.
6. **h depende do caminho?** Não. O mesmo tabuleiro tem sempre o mesmo h; quem muda é g.
7. **Desempate**: f igual → sai quem entrou antes (não o de menor h!).
8. **Movimento da vazia**, não da peça. "Cima" = vazia sobe.
9. h1 + h2 **não** é admissível (superestima); max(h1, h2) = h2 e (h1 + h2)/2 são.

---

## 11. Autoteste

**1.** Calcule h1 e h2 de `7 2 3 / 8 _ 4 / 5 6 1` (objetivo da atividade).
<details><summary>Resposta</summary>
h1 = 3 (7, 5, 1 fora). h2: 7 (0,0)→(2,0) = 2; 5 (2,0)→(2,2) = 2; 1 (2,2)→(0,0) = 4. h2 = 8 (h* = 20).
</details>

**2.** Qual nó cada busca expande? Fronteira: P (g 3, h 4), Q (1, 7), R (5, 1), T (2, 3).
<details><summary>Resposta</summary>
f = P 7, Q 8, R 6, T 5. Custo uniforme: Q (g = 1). Gulosa: R (h = 1). A*: T (f = 5).
</details>

**3.** Gere os sucessores de `8 1 3 / 2 _ 4 / 7 6 5` (g = 0) na ordem C, B, E, D, com h1 e h2.
<details><summary>Resposta</summary>
C: 8 _ 3/2 1 4/7 6 5 → h1 3, h2 5. B: 8 1 3/2 6 4/7 _ 5 → h1 4, h2 5.
E: 8 1 3/_ 2 4/7 6 5 → h1 3, h2 3. D: 8 1 3/2 4 _/7 6 5 → h1 4, h2 5.
Com h1, C e E empatam em f = 4 e sai C (entrou antes): expansão desperdiçada. Com h2, sai E (f = 4) sozinho.
</details>

**4.** Por que h2 domina h1?
<details><summary>Resposta</summary>
Ambas admissíveis e h2(n) ≥ h1(n) em todo n: peça fora do lugar contribui 1 em h1 e ≥ 1 em h2.
</details>

**5.** h1 + h2 é admissível?
<details><summary>Resposta</summary>
Não. Em 1 2 3/8 4 _/7 6 5: h1 + h2 = 1 + 1 = 2 > h* = 1.
</details>

**6.** Em busca em grafo, qual condição garante a otimalidade do A\*?
<details><summary>Resposta</summary>
h consistente (h(n) ≤ c(n,n') + h(n')), ou reabrir estados ao achar caminho melhor (caso 2.3). Em árvore, basta admissível.
</details>

**7.** Mapa do artigo, troque h(B) de 4 para 1. Admissível? Consistente?
<details><summary>Resposta</summary>
Admissível (1 ≤ h*(B) = 5). Não consistente: aresta S→B, h(S) = 6 > 2 + 1 = 3.
</details>

**8.** O A\* gerou o objetivo com f = 11, mas ainda há nó com f = 8 em Abertos. Pode parar?
<details><summary>Resposta</summary>
Não. O teste é na retirada; o nó de f = 8 pode levar ao objetivo com custo menor (caso 2.2 atualiza G).
</details>

**9.** Qual problema relaxado gera h1? E h2?
<details><summary>Resposta</summary>
h1: (c) a peça vai de X para Y sem condição. h2: (a) basta X ser adjacente a Y.
</details>
