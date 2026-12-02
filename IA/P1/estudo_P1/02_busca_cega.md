# Busca cega: largura, profundidade e custo uniforme (P1, 2,0 pontos)

> **O que cai** (orientações do Prof. Clayton): "Simular à mão largura, profundidade e custo
> uniforme numa árvore: em que ordem os nós saem da fronteira, qual objetivo é encontrado e com
> que custo." Cobrado **com as convenções do Prof. André** (slides + lista de busca em árvores).
> As convenções vêm escritas no enunciado: **leia antes de começar**.
>
> Formato esperado: tabela `iteração | nó retirado | fronteira após expansão`, ordem de retirada,
> objetivo encontrado, custo. Mostre as contas (o g de cada nó).

Fontes: `artigo_buscas.pdf` (seções 2–4), `slides-busca-handout.pdf` (slides 2–34),
`lista-exercicios-busca-arvores-1.pdf`. Todas as simulações abaixo foram conferidas com um script.

---

## 1. Formulação de um problema de busca

| Componente | O que é | Quebra-cabeça de 8 peças |
|---|---|---|
| Espaço de estados | todos os estados acessíveis a partir do inicial | 181.440 tabuleiros alcançáveis |
| Estado inicial s0 | onde começa | o tabuleiro dado |
| Ações | o que dá pra fazer em cada estado | mover a vazia: E, D, S, I (nessa ordem) |
| Modelo de transição R(s, a) | estado resultante de aplicar a em s | troca a vazia com a vizinha |
| Objetivo (teste) | condição de término | 1 2 3 / 8 _ 4 / 7 6 5 |
| Custo C(s, a, s') | quanto custa a ação | 1 por movimento |

- **Solução**: sequência de ações do inicial ao objetivo. **Solução ótima**: a de menor custo.
- **Estado** = configuração. **Nó** = estado + caminho (pai, ação, profundidade, **g(n)** = custo
  acumulado desde a raiz). O mesmo estado pode estar em vários nós.
- **Fronteira** = nós gerados e ainda não expandidos. Começa só com o estado inicial.

### Esqueleto de TODAS as buscas (slide 14 / artigo seção 3)

```
1. retire um nó da fronteira (vazia -> FALHA)
2. se ele é objetivo -> devolve a solução           <- teste na RETIRADA
3. expanda o nó (gere os filhos)
4. insira os filhos na fronteira; volte ao 1
```

**A única coisa que muda entre os algoritmos é a regra de retirada** (fila, pilha ou fila de prioridade).

### Árvore × grafo
- **Busca em árvore**: nada impede expandir de novo um estado repetido (no quebra-cabeça, o estado
  inicial reaparece como neto de si mesmo).
- **Busca em grafo**: guarda os explorados (Fechados) e descarta repetidos.
- Na prova de busca cega a figura é uma **árvore**: cada nó aparece uma vez, sem repetidos.

### Critérios de comparação
Completude (acha se existe? reporta falha?), otimalidade (menor custo?), tempo, espaço.
Notação: **b** = fator de ramificação (máx. de filhos); **d** = profundidade da solução mais rasa;
**m** = profundidade máxima (pode ser ∞); **C\*** = custo da solução ótima; **ε** = menor custo de ação.

---

## 2. Os três algoritmos

### 2.1 Busca em largura (BFS)
- "Nós expandidos **na ordem em que foram criados**": fronteira = **FILA (FIFO)**.
- Filhos entram no **fim** da fila, da esquerda para a direita. Sai sempre o da frente.
- Resultado: nível 0, depois todo o nível 1, depois todo o nível 2...
- Teste de objetivo: **na retirada** (convenção do artigo, "com o teste de objetivo feito na retirada").
- **Completa** se o número de ações é finito. **Ótima** se todas as ações têm o **mesmo custo positivo**
  (acha o objetivo **mais raso**). Espaço: **mantém todos os nós na memória**. Tempo e espaço O(b^d).

### 2.2 Busca em profundidade (DFS)
- "**Último nó criado é o primeiro a ser expandido** (pilha em vez de fila)": fronteira = **PILHA (LIFO)**.
- **Recursiva** (lista, Ex. 2): visita o nó atual antes dos filhos; filhos da esquerda para a direita.
- **Iterativa com pilha**: para manter a ordem esquerda → direita, **empilhe os filhos da DIREITA para
  a ESQUERDA** (o filho mais à esquerda é empilhado por último e fica no topo). Ordem igual à recursiva.
- **Não é completa** (ramo pode ser infinito). **Não é ótima** (devolve a primeira solução que
  encontra). Espaço: **só o caminho atual** (+ irmãos pendentes): O(b·m). Tempo O(b^m).

### 2.3 Busca de custo uniforme (UCS)
- Expande o nó da fronteira com **menor custo acumulado g(n)**: fila de prioridade ordenada por g.
- **Teste de objetivo quando o nó é RETIRADO**, não quando é gerado (slide 23, lista Ex. 3).
- **Empate em g**: sai primeiro **quem entrou na fronteira há mais tempo** (lista Ex. 3 / artigo).
- Não usa estimativa do que falta (isso é heurística, h).
- O nome engana: **não** significa que as ações custam o mesmo.
- **Completa** se custos ≥ ε > 0 (estritamente positivos). **Ótima**. Tempo/espaço O(b^(1+⌊C\*/ε⌋)).
- É o Dijkstra dirigido a um objetivo; com custos iguais, expande **na mesma ordem da largura**;
  é o A\* com h = 0.

### 2.4 Profundidade limitada e iterativa (de bônus; nos slides)
- **Limitada (l)**: nós de profundidade l são terminais. Se l < d, **falha** mesmo existindo solução.
  Tempo O(b^l), espaço O(b·l).
- **Iterativa**: repete a limitada com l = 0, 1, 2, ... Completa (b finito), ótima com custo 1,
  espaço do caminho atual O(b·d), tempo O(b^d). Revisita os níveis rasos (conta: b = 2, d = 3,
  objetivo no último nó: 1 + 3 + 7 + 15 = 26 visitas contra 15 da largura).

### 2.5 Quadro comparativo (artigo, seção 4.6)

| Algoritmo | Fronteira | Completa? | Ótima? | Tempo | Espaço |
|---|---|---|---|---|---|
| Largura | fila FIFO | sim, se b finito | sim, se custos iguais | O(b^d) | O(b^d) |
| Custo uniforme | fila de prioridade por g | sim, se custos ≥ ε > 0 | **sim** | O(b^(1+⌊C\*/ε⌋)) | O(b^(1+⌊C\*/ε⌋)) |
| Profundidade | pilha LIFO | **não** | **não** | O(b^m) | O(b·m) |
| Prof. limitada | pilha, corte em l | só se l ≥ d | não | O(b^l) | O(b·l) |
| Prof. iterativa | pilha, l = 0,1,2,... | sim, se b finito | sim, se custos iguais | O(b^d) | O(b·d) |

---

## 3. Receita para simular à mão

1. **Leia as convenções**: ordem dos filhos, quando testa o objetivo, desempate. Circule-as.
2. Monte a tabela `it | retirado | fronteira após expansão`. Linha 0 (opcional): fronteira = [raiz].
3. Escreva a fronteira sempre com o **próximo a sair à esquerda** (frente da fila / topo da pilha /
   menor g). Assim a próxima linha começa pelo primeiro elemento.
4. A cada iteração: **retire** → **teste** (se objetivo, PARE e não expanda) → **expanda** → **insira**:
   - Largura: filhos no **fim** (à direita), na ordem esq → dir.
   - Profundidade: filhos no **começo** (à esquerda), na ordem esq → dir (equivale a empilhar dir → esq).
   - UCS: calcule g(filho) = g(pai) + custo da aresta; **reordene** por g; empate → quem está há mais
     tempo fica na frente (o filho novo vai **depois** dos que já tinham o mesmo g).
5. No fim: ordem de retirada, objetivo, **caminho pelos pais** e **custo** (some as arestas).
6. Folha retirada (sem filhos): a linha mostra a fronteira só sem ela.

Notação da UCS: escreva `A(2)` (ou A₂ como nos slides): rótulo e g.

---

## 4. Exercícios da lista resolvidos

### Ex. 1: largura, percorrendo tudo (fila)

```
          A
        /   \
       B     C
      / \   / \
     D   E F   G
```

| it | retirado | fronteira após expansão |
|---|---|---|
| 0 | – | [A] |
| 1 | A | [B, C] |
| 2 | B | [C, D, E] |
| 3 | C | [D, E, F, G] |
| 4 | D | [E, F, G] |
| 5 | E | [F, G] |
| 6 | F | [G] |
| 7 | G | [] |

Ordem: **A, B, C, D, E, F, G** (nível por nível).

### Ex. 2: profundidade (recursiva e com pilha)

Recursiva: visita A → desce em B → D → E → volta → C → F → G. Ordem **A, B, D, E, C, F, G**.

Iterativa (topo à esquerda). Ao expandir A, **empilha C e depois B** (B no topo):

| it | retirado | pilha após expansão (topo à esquerda) |
|---|---|---|
| 0 | – | [A] |
| 1 | A | [B, C] |
| 2 | B | [D, E, C] |
| 3 | D | [E, C] |
| 4 | E | [C] |
| 5 | C | [F, G] |
| 6 | F | [G] |
| 7 | G | [] |

Mesma ordem da recursiva. Se empilhasse B e depois C (ordem natural), sairia A, C, G, F, B, E, D: a
ordem fica da direita para a esquerda. **É exatamente isso que a "extensão opcional" da lista quer que você perceba.**

### Ex. 3: custo uniforme (objetivo H)

```
                 S
          2/    1|    \4
          A      B      C
        5/ \2  2/ \6     \1
        D   E  F   G      H*
```

| it | retirado (g) | fronteira após expansão, ordenada por g | comentário |
|---|---|---|---|
| 0 | – | [S(0)] | |
| 1 | S(0) | [B(1), A(2), C(4)] | |
| 2 | B(1) | [A(2), F(3), C(4), G(7)] | F = 1+2, G = 1+6 |
| 3 | A(2) | [F(3), C(4), E(4), G(7), D(7)] | E(4) entra **depois** de C(4); D(7) depois de G(7) |
| 4 | F(3) | [C(4), E(4), G(7), D(7)] | F é folha |
| 5 | C(4) | [E(4), H(5), G(7), D(7)] | empate C×E: C entrou antes; **H gerado, não testado** |
| 6 | E(4) | [H(5), G(7), D(7)] | folha |
| 7 | H(5) | objetivo retirado: PARA | |

Ordem: S, B, A, F, C, E, H. **Caminho S → C → H, custo 4 + 1 = 5.** D e G nunca são expandidos.

---

## 5. Exemplo-chave: três buscas, três objetivos

```
                    S
           2/      6|       \3
           A        B        C
         4/ \1      |9       |2
         D   E      G1*      F
         |1  |2              |5
        G3*  G2*             H
```

**Largura** (fila):

| it | retirado | fronteira |
|---|---|---|
| 1 | S | [A, B, C] |
| 2 | A | [B, C, D, E] |
| 3 | B | [C, D, E, G1] |
| 4 | C | [D, E, G1, F] |
| 5 | D | [E, G1, F, G3] |
| 6 | E | [G1, F, G3, G2] |
| 7 | G1 | objetivo: PARA |

→ **G1, custo 6 + 9 = 15** (o mais raso, nível 2; não é o mais barato).

**Profundidade** (pilha, topo à esquerda): S → [A, B, C]; A → [D, E, B, C]; D → [G3, E, B, C]; G3 objetivo.
→ **G3, custo 2 + 4 + 1 = 7** (primeiro do ramo esquerdo).

**Custo uniforme**:

| it | retirado | fronteira |
|---|---|---|
| 1 | S(0) | [A(2), C(3), B(6)] |
| 2 | A(2) | [C(3), E(3), B(6), D(6)] |
| 3 | C(3) | [E(3), F(5), B(6), D(6)] |
| 4 | E(3) | [F(5), G2(5), B(6), D(6)] |
| 5 | F(5) | [G2(5), B(6), D(6), H(10)] |
| 6 | G2(5) | objetivo: PARA |

→ **G2, custo 2 + 1 + 2 = 5** (ótimo). Repare no empate F(5) × G2(5): F entrou antes e sai antes.

### Exemplo do slide 24 (UCS, Prof. André) e do artigo (mapa de rotas)
- Slide: A0 → [B3, D3]; B3 → [D3, C5, F12]; D3 → [C5, E7, F12]; C5 → [E7, F12] (A gerado de C é
  descartado, já alcançado com custo menor); E7 → [F11, F12]; F11 → **solução de custo 11**, A → D → E → F.
- Artigo: S0 → [B2, A5]; B2 → [A5, C5]; A5 → [C5, G10]; C5 → [G7]; G7 → custo 7, S → B → C → G.
  G10 foi **gerado** antes, mas como o teste é na retirada, o caminho de custo 7 chega antes.

---

## 6. Pegadinhas

1. **Largura acha o mais RASO, não o mais barato.** Só é ótima com custos iguais.
2. **UCS testa na RETIRADA.** Se testar na geração, devolve o primeiro objetivo gerado (pode ser caro).
3. **Objetivo retirado = PARE.** Não expanda o objetivo nem continue a tabela.
4. **Empate na UCS**: quem entrou antes sai antes. Ao inserir um filho com g igual a nós já na fila,
   ele vai **depois** deles. Se o enunciado mudar o desempate (ex.: alfabético), o objetivo
   devolvido pode mudar, com o mesmo custo.
5. **DFS iterativa**: empilhar dir → esq. Na tabela com topo à esquerda, os filhos aparecem na
   frente, na ordem natural (esq → dir).
6. **Profundidade não é ótima nem completa**, mas é a que menos usa memória (O(b·m)).
7. **"Custo uniforme" não é "custos iguais"**: o nome engana.
8. **Com custos iguais, UCS = largura** (mesma ordem, com o desempate FIFO).
9. **Expandidos × retirados**: o objetivo é retirado, mas não expandido. Leia o que a questão conta.
10. O custo do caminho é a **soma das arestas** até o objetivo, não o número de nós retirados.
11. Na largura, o g não ordena nada: anote-o só para calcular o custo no fim.

---

## 7. Autoteste

**1.** Que estrutura é a fronteira da largura, da profundidade e da UCS?
<details><summary>Resposta</summary>Fila FIFO; pilha LIFO; fila de prioridade ordenada por g(n).</details>

**2.** Quando a UCS testa se o nó é objetivo? E o desempate?
<details><summary>Resposta</summary>Quando o nó é <b>retirado</b> da fronteira. Empate em g: sai quem entrou há mais tempo.</details>

**3.** A largura é ótima? Em que condição?
<details><summary>Resposta</summary>Só se todas as ações têm o mesmo custo positivo: ela acha a solução mais rasa.</details>

**4.** Qual busca não é completa e por quê? Qual o espaço dela?
<details><summary>Resposta</summary>Profundidade: um ramo pode ser infinito. Espaço O(b·m), só o caminho atual (e irmãos pendentes).</details>

**5.** Expansão de A gera os filhos B, C, D (esq → dir). Em que ordem empilhar na DFS iterativa?
<details><summary>Resposta</summary>D, depois C, depois B (direita para a esquerda): B fica no topo e sai primeiro.</details>

**6.** Fronteira da UCS (ordem de inserção): P(5), Q(3), R(7, objetivo), T(3). Quem sai?
<details><summary>Resposta</summary>Q: menor g, empata com T, mas entrou antes. R não para a busca enquanto não for retirado.</details>

**7.** Árvore: S –10→ A –1→ G1; S –1→ B –1→ C –1→ D –1→ G2; S –3→ E –3→ G3 (filhos de S: A, B, E).
Qual objetivo e custo para largura, profundidade e UCS?
<details><summary>Resposta</summary>
Largura: S, A, B, E, G1 → G1, custo 11.<br>
Profundidade: S, A, G1 → G1, custo 11.<br>
UCS: S0 → [B1, E3, A10]; B1 → [C2, E3, A10]; C2 → [E3, D3, A10] (E entrou antes de D);
E3 → [D3, G3(6), A10]; D3 → [G2(4), G3(6), A10]; G2 → <b>custo 4</b>.
</details>

**8.** Prof. limitada com l = 2 numa árvore cujo único objetivo está na profundidade 3. O que acontece?
<details><summary>Resposta</summary>Falha: os nós de profundidade 2 são terminais e o objetivo nunca é gerado (l &lt; d).</details>

**9.** Por que testar na retirada garante a otimalidade da UCS?
<details><summary>Resposta</summary>A fila sai em ordem crescente de g; quando o objetivo sai, todo caminho ainda na fronteira custa pelo menos o mesmo, então nenhum caminho mais barato ficou para trás.</details>

**10.** Com todas as ações de custo 1, a UCS expande em que ordem?
<details><summary>Resposta</summary>Na mesma ordem da largura (g = profundidade; desempate FIFO = fila).</details>

---

### Cola mental (30 segundos antes da prova)
```
LARGURA   = FILA     -> nível a nível    -> objetivo mais RASO   -> ótima só c/ custos iguais
PROFUND.  = PILHA    -> ramo esquerdo    -> 1º que achar         -> nem completa nem ótima, O(bm)
UCS       = menor g  -> teste na RETIRADA, empate: quem entrou antes -> ótima (custos ≥ ε > 0)
Objetivo retirado -> PARA. Custo = soma das arestas do caminho.
```
