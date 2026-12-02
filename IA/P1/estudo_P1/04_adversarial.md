# 04 — Busca adversarial: Minimax e poda alfa-beta (vale 2,0)

> Fontes: `artigo_minimax.pdf` (Prof. Clayton, principal), `aula_busca_adversarial.pdf`, lista resolvida
> (Murilo), `adversarial.py` / `Minimax_Lab.ipynb`. Todas as árvores deste arquivo foram conferidas
> por script (minimax + alfa-beta registrando as folhas não visitadas).

## 0. O que cai (palavras do professor)

"Calcular os valores Minimax numa árvore de jogo, escolher a jogada e aplicar a poda alfa-beta,
explicando por que um ramo pode ser cortado."

Formato provável, com filhos visitados da **esquerda para a direita**:
- **(a)** valor minimax de cada nó;
- **(b)** jogada escolhida pela raiz (a1, a2, a3... ou o nó B, C, D);
- **(c)** quais folhas/ramos a alfa-beta poda e por quê, com **α e β no momento do corte**;
- às vezes: quantas folhas foram avaliadas, a contagem de nós b^m e o efeito da ordenação.

---

## 1. Vocabulário mínimo

- **MAX**: o jogador que estamos ajudando a decidir (a IA), que quer o **maior** valor. **MIN** é o adversário e quer o **menor**.
  MAX não é "sempre o X": é quem estamos ajudando. Por convenção (lab e livro), X começa e é MAX.
- **Jogo de soma zero**: o ganho de um é exatamente a perda do outro, então **um único número**
  (do ponto de vista de MAX) descreve o resultado para os dois. Analogia do cabo de guerra.
- **Ply**: um lance de um único jogador. Cada nível da árvore corresponde a um ply.
- **Utilidade**: valor de um estado **terminal** do ponto de vista de MAX (velha: +1 vitória, 0 empate, −1 derrota).
  *Erro comum:* pedir a utilidade de um estado no meio do jogo. Ela só existe em estados terminais.

### Os seis componentes de um jogo (Russell & Norvig)

| Componente | Pergunta | Jogo da velha |
|---|---|---|
| `S0` | Como o jogo começa? | tabuleiro vazio |
| `To-Move(s)` | De quem é a vez em s? | X ou O |
| `Actions(s)` | Que jogadas são legais em s? | casas vazias |
| `Result(s, a)` | Que estado surge após a jogada a? | o novo tabuleiro (um **filho**) |
| `Is-Terminal(s)` | O jogo acabou? | alguém venceu ou houve empate |
| `Utility(s, p)` | Quanto vale o final s para p? | +1, 0, −1 |

Exemplo da lista (X no centro, casa 5): `To-Move = O` (MIN); `Actions = {1,2,3,4,6,7,8,9}`;
`Result(s,3)` = X no centro e O na casa 3; `Is-Terminal = falso`. Com X em {1,5,9}:
`Utility(s,X) = +1`, `Utility(s,O) = −1`.

---

## 2. Minimax

**Ideia:** a melhor jogada é a que **garante** o melhor resultado mesmo que o adversário jogue bem.
São três passos: **explorar** até as folhas, **calcular** a utilidade delas e **propagar** para cima
(max em nó MAX, min em nó MIN).

```
            ┌ Utility(s, MAX)                      se Is-Terminal(s)
Minimax(s) =┤ max_{a∈Actions(s)} Minimax(Result(s,a))   se To-Move(s) = MAX
            └ min_{a∈Actions(s)} Minimax(Result(s,a))   se To-Move(s) = MIN
```

**Receita de prova, de baixo para cima:**
1. Marque os níveis: raiz = MAX, depois MIN, MAX... alternando.
2. Comece no nível logo acima das folhas: nó MIN fica com o **menor** filho e nó MAX com o **maior**.
3. Suba nível a nível. Nenhum nó tem valor antes de todos os filhos terem.
4. **Decisão (de cima para baixo):** a jogada é a aresta para o filho cujo valor é **igual ao valor da raiz**.

O valor minimax é uma **garantia**: é o mínimo que MAX obtém contra qualquer resposta. O minimax
não "prevê" a jogada de MIN; ele considera todas e se protege da pior. Se MIN errar, MAX só ganha mais.

No código, MAX começa com `−∞` e MIN com `+∞`. Começar em 0 é erro, porque se todos os filhos
fossem negativos a função devolveria 0, um valor que não existe na árvore.

**Custo:** tempo **O(b^m)** (b = fator de ramificação, m = profundidade máxima) e memória **O(b·m)**,
porque é uma busca em profundidade. O gargalo é o tempo.
Nós na árvore: `1 + b + … + b^m = (b^{m+1} − 1)/(b − 1)`.
- b=3, m=3: 27 folhas, 40 nós no total (artigo).
- b=4, m=2: 16 folhas, 21 nós no total (lista, ex. 3).

---

## 3. Poda alfa-beta

| | Significado | Início | Muda como |
|---|---|---|---|
| **α** | melhor valor que **MAX** já tem garantido no caminho atual ("pelo menos") | −∞ | só **sobe**, atualizado em nó MAX |
| **β** | melhor valor que **MIN** já tem garantido no caminho atual ("no máximo") | +∞ | só **desce**, atualizado em nó MIN |

**Condição de poda (artigo): quando α ≥ β num nó, os filhos ainda não examinados são ignorados.**
O corte acontece também na **igualdade** (o código do lab usa `v >= beta` em MAX e `v <= alfa` em MIN).

### Mecânica
- **α e β descem**: cada filho recebe o par (α, β) atual do pai.
- **Valores sobem**: o filho devolve o valor dele, e o pai atualiza:
  - nó **MAX**: `v = max(v, filho)` e `α = max(α, v)`;
  - nó **MIN**: `v = min(v, filho)` e `β = min(β, v)`.
- Depois de cada filho, teste **α ≥ β** e, se valer, corte os irmãos restantes.

### As duas situações de corte
- **Corte num nó MIN** (o mais comum na prova): o nó MIN acha um filho com valor ≤ α.
  O nó vale **no máximo β ≤ α**, e MAX lá em cima já tem α garantido por outro ramo,
  então nunca escolheria este nó.
- **Corte num nó MAX** (aparece em profundidade 3): o nó MAX acha um filho com valor ≥ β.
  O nó vale **pelo menos α ≥ β**, e MIN lá em cima já tem β garantido por outro ramo,
  então nunca deixaria o jogo vir para cá.

### Justificativa de uma linha (modelo para copiar)
> "Após a folha **x**, o nó C (MIN) vale **no máximo x**; como MAX já garante **α = 3** pelo ramo B,
> **α = 3 ≥ β = x**, então as folhas restantes de C não podem mudar a decisão e são podadas."

### Por que é seguro
A poda **não é heurística**: devolve **exatamente** o mesmo valor e a mesma jogada que o minimax.
Ela só descarta um ramo quando os limites α e β **provam** que ele não pode melhorar a decisão.
O "Erro 2" do slide é cortar sem essa prova, o que pode eliminar a jogada ótima.

### Ordenação de jogadas
- A eficácia depende da **ordem** em que os filhos são visitados.
- **Ordenação perfeita** (melhor jogada primeiro): de **O(b^m)** para **O(b^{m/2})**. O fator de ramificação
  efetivo vira **√b** (no xadrez, ≈ 6 em vez de 35), e no mesmo tempo dá para olhar **duas vezes mais fundo**.
- Ordenação aleatória: ≈ **O(b^{3m/4})**.
- Pior ordem (o melhor filho por último): nenhuma poda, e o custo é igual ao do minimax.

### Quando nem alfa-beta basta (H-Minimax)
- Xadrez: b ≈ 35, m ≈ 80 dá 35^80 ≈ 10^123 nós. Com poda ideal ainda são 35^40 ≈ 10^61.
- Solução: **cortar a busca** numa profundidade d e trocar `utility` por **`eval(s)`**, uma **função de
  avaliação heurística**, por exemplo linear ponderada Σ wᵢ fᵢ(s) (peão 1, cavalo/bispo 3, torre 5, dama 9).
- **Efeito do horizonte**: avaliar uma posição instável (captura pendente) engana o algoritmo.
  A mitigação é a **busca de quiescência**.
- Números do jogo da velha: minimax visita 549.946 nós e alfa-beta 18.297 (cerca de 30× menos), com o mesmo valor 0 (empate).
- Lig4 (lista, ex. 5): b=7, até 42 jogadas, 7^42 ≈ 3×10^35. Mesmo a alfa-beta ideal dá 7^21 ≈ 5,6×10^17,
  então a escolha é **alfa-beta + corte de profundidade + avaliação heurística**.

---

## 4. Exemplos resolvidos

### 4.1 Árvore canônica (AIMA Fig. 5.2): artigo, slides e lista ex. 2

```
                    A (MAX)
          a1/         |a2         \a3
        B (MIN)     C (MIN)      D (MIN)
       /  |  \     /  |  \      /  |  \
      3  12   8   2   4   6   14   5   2
```
**Minimax:** B = min(3,12,8) = 3; C = min(2,4,6) = 2; D = min(14,5,2) = 2; A = max(3,2,2) = **3, via a1**.
"Por que não a3, que tem o 14?" Porque em D quem escolhe é MIN, que fica com 2.

**Alfa-beta:**

| Nó | Evento | α | β | O que acontece |
|---|---|---|---|---|
| B | folhas 3, 12, 8 | −∞ | 3 | B = 3 e na raiz α passa a 3 |
| C | folha 2 | 3 | 2 | **α=3 ≥ β=2: CORTE**, folhas 4 e 6 podadas |
| D | 14, 5, 2 | 3 | 14→5→2 | β só fica ≤ α na última folha, então nada é podado |

Raiz = 3 via a1. Foram avaliadas **7 de 9** folhas, com **4 e 6 podadas**.
Se a ordem de D for trocada para (2, 5, 14), o corte acontece já na primeira folha e **5 e 14** também são podadas (4 podas).

### 4.2 Exercício do artigo (slide 21): folhas 4,10,8 | 9,7,6 | 5,12,3

```
                    A (MAX)
          a1/         |a2         \a3
        B (MIN)     C (MIN)      D (MIN)
       /  |  \     /  |  \      /  |  \
      4  10   8   9   7   6    5  12   3
```
- B = min(4,10,8) = 4, então α = 4 na raiz.
- C recebe α = 4. Folhas 9, 7, 6 dão β = 9, 7, 6, sempre > 4, então **nenhuma poda**. C = 6 e α = max(4,6) = **6**.
- D recebe α = 6, β = +∞. A folha 5 dá β = 5, e **α=6 ≥ β=5: CORTE**. **12 e 3 podadas.** D ≤ 5.
- Raiz = max(4, 6, ≤5) = **6, ação a2**. São 7 folhas avaliadas e 2 podadas.
- Pegadinha: **não há poda em C**, porque todas as folhas de C são maiores que α = 4.

### 4.3 Lista, ex. 4: folhas 6,10,4 | 9,7,5 | 3,8,2

| Nó | Folha | α | β | O que acontece |
|---|---|---|---|---|
| B | 6 | −∞ | 6 | MIN encontra 6 |
| B | 10 | −∞ | 6 | não melhora |
| B | 4 | −∞ | 4 | B = 4 e na raiz α = 4 |
| C | 9 | 4 | 9 | β > α |
| C | 7 | 4 | 7 | β > α |
| C | 5 | 4 | 5 | C = 5 e na raiz α = 5 |
| D | 3 | 5 | 3 | **β ≤ α: poda** |
| D | 8, 2 | – | – | não visitadas |

Minimax: B=4, C=5, D=2, raiz = **5 via a2**. São 7 folhas avaliadas (6,10,4,9,7,5,3) e **8 e 2 podadas**.
Note que com poda D aparece como "≤ 3", embora seu valor real seja 2. O valor da raiz não muda.

### 4.4 Exercícios dos slides

- **Slide 15** (7,4,10 | 6,9,2 | 8,5,11): B=4, C=2, D=5, raiz = **5 via a3**. Com alfa-beta, **nenhuma poda**:
  em C o 2 só aparece como última folha, e em D tudo é > 4.
- **Slide "calcule à mão"** (5,9,3 | 4,2,11 | 1,8,6): B=3, C=2, D=1, raiz = **3 via a1**.
  Em C, a folha 4 dá β=4 > 3 e segue; a folha 2 dá **β=2 ≤ α=3**, então **11 é podada**.
  O gabarito do slide pergunta só sobre C, mas em D a folha 1 dá **β=1 ≤ 3**, então **8 e 6 também são podadas**
  (3 podas no total, 6 folhas avaliadas).

### 4.5 Profundidade 3 (MAX-MIN-MAX, b=2): corte em nó MAX e poda de subárvore inteira

```
                       A (MAX)
               /                  \
           B (MIN)               C (MIN)
          /      \              /      \
      D (MAX)  E (MAX)      F (MAX)  G (MAX)
       /  \     /  \         /  \     /  \
      3    5   6    9       1    2   0   -1
      L1  L2  L3   L4      L5   L6  L7   L8
```
Minimax: D=5, E=9, F=2, G=0, B=min(5,9)=5, C=min(2,0)=0, A=max(5,0) = **5, jogada para B**.

Alfa-beta (α, β na entrada de cada nó):
1. A(−∞,+∞) passa para B(−∞,+∞) e daí para D(−∞,+∞). L1=3 dá α=3, L2=5 dá α=5. D devolve 5 e em B **β = 5**.
2. E recebe (−∞, 5). L3=6 dá α=6, e **α=6 ≥ β=5: CORTE em nó MAX**. **L4 (9) podada**.
   Motivo: E vale ≥ 6, e MIN em B já garante 5 por D, então nunca iria para E. B = 5 e na raiz **α = 5**.
3. C recebe (5, +∞) e F recebe (5, +∞). L5=1 e L6=2 não mudam α (5 > 2). F devolve 2 e em C **β = 2**.
   Agora **α=5 ≥ β=2: CORTE em C**, e a **subárvore G inteira é podada (L7 = 0, L8 = −1)**.
   Motivo: C vale ≤ 2, e MAX já garante 5 por B.
4. Raiz = 5. Folhas avaliadas: L1, L2, L3, L5, L6 (5). Podadas: **L4, L7, L8**.

Pegadinha: quando o corte poda um **nó interno**, todas as folhas abaixo dele são podadas.

---

## 5. Pegadinhas

1. **A poda não muda o valor da raiz nem a jogada.** Ela não é aproximação.
2. **As podas dependem da ordem.** A mesma árvore com filhos em outra ordem poda folhas diferentes,
   em quantidade diferente, mas sempre com o mesmo valor na raiz.
3. **Diga exatamente qual folha é podada**: são os irmãos **à direita** do filho que disparou o corte,
   mais tudo o que está abaixo deles. A folha que disparou o corte **foi avaliada**.
4. **Corte na igualdade** (α = β) também vale. Exemplo: α = 0 e uma folha 0 num nó MIN corta.
5. **Corte na última folha não poda nada**, porque não sobra irmão (D da árvore canônica).
6. **Nó podado tem só um limite** na alfa-beta (C ≤ 2, E ≥ 6). O valor minimax "de verdade" só se conhece sem poda.
   Se a pergunta for "valor minimax de cada nó", calcule o minimax completo.
7. **Não compare com a maior folha.** O que importa é o valor **garantido** do ramo anterior (α), não as folhas dele.
8. **Empate na raiz**: siga a convenção do enunciado. Na falta dela, fique com o filho mais à esquerda (o primeiro encontrado).
9. **Utility só existe em estado terminal.** Para estado não terminal (busca com corte de profundidade), usa-se **eval**.
10. **O minimax não prevê o adversário**: ele considera todas as respostas e assume a pior.

---

## 6. Autoteste

**1.** Árvore MAX-MIN, folhas 5,3,9 | 2,8,7 | 6,1,4 (esquerda para a direita). Valores, jogada e podas?
<details><summary>Resposta</summary>

B=3, C=2, D=1, raiz = 3 via a1 (B). Em C, a folha 2 dá α=3 ≥ β=2, então 8 e 7 são podadas.
Em D, 6 dá β=6 (segue) e 1 dá α=3 ≥ β=1, então 4 é podada. São 6 folhas avaliadas e 3 podadas.
</details>

**2.** O que α representa e quando ele muda?
<details><summary>Resposta</summary>

É o melhor valor que MAX já garantiu no caminho atual ("pelo menos"). Começa em −∞, só sobe e é
atualizado em nós MAX.
</details>

**3.** Com ordenação perfeita, qual a complexidade da alfa-beta? E o que isso significa na prática?
<details><summary>Resposta</summary>

O(b^{m/2}), contra O(b^m) do minimax. O fator efetivo vira √b, o que permite buscar cerca de duas vezes mais fundo no mesmo tempo.
</details>

**4.** Folhas 1,2,3 | 4,5,6 | 7,8,9. Quantas podas? E se a ordem dos ramos for 7,8,9 | 4,5,6 | 1,2,3?
<details><summary>Resposta</summary>

Na primeira ordem não há nenhuma poda (raiz 7 via D, 9 folhas avaliadas): é o pior caso, com o melhor ramo por último.
Na segunda, a raiz continua 7 (agora via B). Em C, 4 ≤ α=7 corta 5 e 6. Em D, 1 ≤ 7 corta 2 e 3. São 4 podas.
</details>

**5.** Num nó MAX profundo, α = 7 e β = 6 depois da primeira folha. O que se conclui?
<details><summary>Resposta</summary>

α ≥ β, então há corte: o nó MAX vale ≥ 7, mas o MIN acima já garante 6 por outro filho e nunca
escolheria este ramo. Os irmãos restantes são podados.
</details>

**6.** b = 3 e m = 4: quantas folhas e quantos nós? E com poda ideal, cerca de quantas folhas?
<details><summary>Resposta</summary>

3^4 = 81 folhas e (3^5 − 1)/2 = 121 nós. Com poda ideal, cerca de b^{m/2} = 3^2 = 9 (ordem de grandeza).
</details>

**7.** Verdadeiro ou falso: "a alfa-beta pode devolver um valor diferente do minimax, mas próximo".
<details><summary>Resposta</summary>

Falso. Ela devolve exatamente o mesmo valor e a mesma jogada, porque só poda o que está provado ser irrelevante.
</details>
