#set document(title: "Exercício AG 02 · A mochila da Defesa Civil", author: "Murilo Tomaz Gonzaga")
#set page(paper: "a4", margin: (x: 2.2cm, y: 2cm), numbering: "1")
#set text(lang: "pt", size: 10.5pt)
#set par(justify: true, leading: 0.62em)
#set table(stroke: 0.4pt + luma(170), inset: 5pt)
#show heading.where(level: 2): it => block(above: 1.3em, below: 0.7em, text(size: 12.5pt, it))

#let k(x) = text(weight: "bold", x)
#let tab(cols, ..cells) = align(center, table(columns: cols, align: center + horizon, ..cells))

#align(center)[
  #text(size: 9pt, fill: luma(90))[UNESP · Faculdade de Ciências · Câmpus de Bauru · Computação Evolutiva · Prof. Dr. Clayton Pereira]
  #v(0.4em)
  #text(size: 16pt, weight: "bold")[Exercício AG 02: A mochila da Defesa Civil]
  #v(0.3em)
  #text(size: 11pt)[*Aluno:* Murilo Tomaz Gonzaga #h(1.5em) *RA:* 241024684]
]

#v(0.6em)
Capacidade de 16 kg. Itens (peso, valor): 1 (3, 10), 2 (2, 7), 3 (1, 4), 4 (6, 13), 5 (4, 8), 6 (5, 12), 7 (7, 17). Soma de todos os valores: 71. Soma de todos os pesos: 28 kg.

== Parte A · Antes do AG

#k[A1.] Cada um dos 7 genes vale 0 ou 1, então existem $2^7 = bold(128)$ mochilas diferentes.

#k[A2 a A4.] Razões valor/peso:

#tab(8,
  [Item], [1], [2], [3], [4], [5], [6], [7],
  [valor/peso], [10/3 = 3,33], [7/2 = 3,50], [4/1 = 4,00], [13/6 = 2,17], [8/4 = 2,00], [12/5 = 2,40], [17/7 = 2,43],
)

Ordem decrescente: 3, 2, 1, 7, 6, 4, 5.

#tab(3,
  [Item], [Decisão], [Peso acumulado],
  [3], [entra], [0 + 1 = 1],
  [2], [entra], [1 + 2 = 3],
  [1], [entra], [3 + 3 = 6],
  [7], [entra], [6 + 7 = 13],
  [6], [pulado (13 + 5 = 18 > 16)], [13],
  [4], [pulado (13 + 6 = 19 > 16)], [13],
  [5], [pulado (13 + 4 = 17 > 16)], [13],
)

Peso 1 + 2 + 3 + 7 = 13; valor 4 + 7 + 10 + 17 = 38.

#k[A2:] valor total = *38*. #h(1em) #k[A3:] peso total = *13 kg*. #h(1em) #k[A4:] itens *{1, 2, 3, 7}*.

== Parte B · Avaliar a população

#tab(7,
  [Ind.], [Cromossomo], [Itens], [Peso (kg)], [Valor], [Cabe?], [Aptidão],
  [I1], [`1100110`], [1, 2, 5, 6], [3 + 2 + 4 + 5 = 14], [10 + 7 + 8 + 12 = 37], [sim], [#k[B1] = 37],
  [I2], [`1111010`], [1, 2, 3, 4, 6], [3 + 2 + 1 + 6 + 5 = 17], [10 + 7 + 4 + 13 + 12 = 46], [não], [#k[B2] = 0],
  [I3], [`1010101`], [1, 3, 5, 7], [3 + 1 + 4 + 7 = 15], [10 + 4 + 8 + 17 = 39], [sim], [#k[B3] = 39],
  [I4], [`0101100`], [2, 4, 5], [2 + 6 + 4 = 12], [7 + 13 + 8 = 28], [sim], [#k[B4] = 28],
  [I5], [`1001011`], [1, 4, 6, 7], [3 + 6 + 5 + 7 = 21], [10 + 13 + 12 + 17 = 52], [não], [#k[B5] = 0],
  [I6], [`0110010`], [2, 3, 6], [2 + 1 + 5 = 8], [7 + 4 + 12 = 23], [sim], [#k[B6] = 23],
)

#k[B7.] Aptidão média = (37 + 0 + 39 + 28 + 0 + 23) / 6 = 127 / 6 = *21,17*.

#k[B8.] *2* indivíduos são inválidos (I2 e I5).

Isso responde à pergunta que guia o exercício. I5 tem o maior valor da população (52), mas pesa 21 kg, 5 kg acima do limite, e pela regra da aula sua aptidão vira 0. Ele junta os itens que mais valem, e esses itens também são dos mais pesados.

== Parte C · Uma geração

#k[C1 a C4.] Torneios com $k = 2$: \
#k[C1:] T1 = I2 (0) × I4 (28), vence *I4*. \
#k[C2:] T2 = I1 (37) × I6 (23), vence *I1*. \
#k[C3:] T3 = I5 (0) × I3 (39), vence *I3*. \
#k[C4:] T4 = I4 (28) × I6 (23), vence *I4*.

#k[C5 a C8.] Cruzamento de um ponto.

- T1 = I4 = `010|1100` e T2 = I1 = `110|0110`, corte após o gene 3.
  #k[C5:] filho 1 = `010` + `0110` = *`0100110`*. #h(1em) #k[C6:] filho 2 = `110` + `1100` = *`1101100`*.
- T3 = I3 = `1010|101` e T4 = I4 = `0101|100`, corte após o gene 4.
  #k[C7:] filho 3 = `1010` + `100` = *`1010100`*. #h(1em) #k[C8:] filho 4 = `0101` + `101` = *`0101101`*.

#k[C9 a C14.]

#tab(6,
  [Filho], [Cromossomo], [Itens], [Peso (kg)], [Valor], [Aptidão],
  [1], [`0100110`], [2, 5, 6], [2 + 4 + 5 = 11], [7 + 8 + 12 = 27], [#k[C9] = 27],
  [2], [`1101100`], [1, 2, 4, 5], [3 + 2 + 6 + 4 = 15], [10 + 7 + 13 + 8 = 38], [#k[C10] = 38],
  [3], [`1010100`], [1, 3, 5], [3 + 1 + 4 = 8], [10 + 4 + 8 = 22], [#k[C11] = 22],
  [4], [`0101101`], [2, 4, 5, 7], [2 + 6 + 4 + 7 = 19], [7 + 13 + 8 + 17 = 45], [#k[C12] = 0 (19 > 16)],
  [2′ (mutado)], [#k[C13] = `1111100`], [1, 2, 3, 4, 5], [3 + 2 + 1 + 6 + 4 = 16], [10 + 7 + 4 + 13 + 8 = 42], [#k[C14] = 42],
)

O filho 2′ sai do filho 2 (`1101100`) com o gene 3 trocado de 0 para 1, o que coloca a lanterna e o rádio na mochila e deixa o peso em exatamente 16 kg.

Sim: o melhor filho da geração é o 2′, com aptidão 42, que supera o melhor da população (I3, com 39) e a gulosa (38).

== Parte D · Da nota ao custo

#align(center)[$"custo" = -"valor" + lambda dot "excesso", quad "excesso" = max(0, "peso" - 16)$]

#k[D0.] Numa mochila válida o excesso é 0, então o custo é exatamente −valor. A mochila de maior valor é também a de menor custo, e maximizar um equivale a minimizar o outro.

Tabela com $lambda = 1$:

#tab(5,
  [Ind.], [Valor], [Peso], [Excesso], [Custo],
  [I1], [37], [14], [0], [−37 + 1·0 = −37],
  [I2], [46], [17], [1], [−46 + 1·1 = #k[−45]],
  [I3], [39], [15], [0], [−39 + 1·0 = −39],
  [I4], [28], [12], [0], [−28 + 1·0 = −28],
  [I5], [52], [21], [5], [−52 + 1·5 = #k[−47]],
  [I6], [23], [8], [0], [−23 + 1·0 = −23],
)

#k[D1.] Custo de I2 = *−45*. #h(1em) #k[D2.] Custo de I5 = *−47*.

#k[D3.] O menor custo é o de *I5* (−47). Esse resultado não serve para a Defesa Civil, porque I5 pesa 21 kg e não pode sair do quartel. Com $lambda = 1$ a multa dele é de apenas 5 pontos, e ele tem 13 pontos de valor a mais que I3.

#k[D4.] $-46 + lambda dot 1 > -39 arrow.r.double lambda > 7$, logo o menor inteiro é $bold(lambda = 8)$.

#k[D5.] $-52 + lambda dot 5 > -39 arrow.r.double 5 lambda > 13 arrow.r.double lambda > "2,6"$, logo o menor inteiro é $bold(lambda = 3)$.

#k[D6.] *I2* exige o λ maior. Ele passa do limite em só 1 kg e ainda assim tem 7 pontos a mais que I3, então a multa por kg precisa passar de 7. I5 tem 13 pontos a mais, mas com 5 kg de excesso, o que dá 13/5 = 2,6 pontos por kg. Quanto mais valor o inválido ganha por kg excedido, maior a multa necessária.

#k[D7.] Com $lambda = 8$: custo de I2 = −46 + 8·1 = *−38* (maior que os −39 de I3, como pedido em D4).

#k[D8.] Seja $lambda = 10 + 7 + 4 + 13 + 8 + 12 + 17 = bold(71)$.
Uma mochila inválida tem valor de no máximo 71 (todos os itens) e excesso de pelo menos 1 kg, então seu custo é $>= -71 + 71 dot 1 = 0$.
Uma mochila válida não vazia tem valor de pelo menos 4 (o item mais barato) e excesso 0, então seu custo é $<= -4 < 0$.
Assim, qualquer inválida tem custo maior que qualquer válida não vazia, em qualquer população.

== Parte E · Permutação + decodificador

#k[E1.] $7! = bold(5040)$ permutações.

#k[E2.] P1 = 5 7 6 3 2 4 1:

#tab(4,
  [Item], [Peso], [Decisão], [Acumulado],
  [5], [4], [aceito], [4],
  [7], [7], [aceito], [11],
  [6], [5], [aceito], [16],
  [3], [1], [pulado (17 > 16)], [16],
  [2], [2], [pulado (18 > 16)], [16],
  [4], [6], [pulado (22 > 16)], [16],
  [1], [3], [pulado (19 > 16)], [16],
)
Itens {5, 7, 6}; valor 8 + 17 + 12 = *37*.

#k[E3.] P2 = 7 1 2 3 4 6 5:

#tab(4,
  [Item], [Peso], [Decisão], [Acumulado],
  [7], [7], [aceito], [7],
  [1], [3], [aceito], [10],
  [2], [2], [aceito], [12],
  [3], [1], [aceito], [13],
  [4], [6], [pulado (19 > 16)], [13],
  [6], [5], [pulado (18 > 16)], [13],
  [5], [4], [pulado (17 > 16)], [13],
)
Itens {7, 1, 2, 3}; valor 17 + 10 + 7 + 4 = *38*.

#k[E4.] Início de P1 (5 7 6) + final de P2 (3 4 6 5): filho = *5 7 6 3 4 6 5*.

#k[E5.] Ficaram *2* itens de fora (1 e 2), e os itens 6 e 5 aparecem duas vezes. Uma permutação precisa ter cada item exatamente uma vez, então esse filho não descreve uma ordem dos 7 itens. É por isso que a permutação precisa de um cruzamento próprio, como o OX.

#k[E6.] Copiando as posições 3 a 5 de P1: `_ _ 6 3 2 _ _`. Os itens que faltam, na ordem em que aparecem em P2, são 7, 1, 4, 5. Filho OX = *7 1 6 3 2 4 5*.

#k[E7.] Decodificação do filho OX:

#tab(4,
  [Item], [Peso], [Decisão], [Acumulado],
  [7], [7], [aceito], [7],
  [1], [3], [aceito], [10],
  [6], [5], [aceito], [15],
  [3], [1], [aceito], [16],
  [2], [2], [pulado (18 > 16)], [16],
  [4], [6], [pulado (22 > 16)], [16],
  [5], [4], [pulado (20 > 16)], [16],
)
Itens {7, 1, 6, 3}; valor 17 + 10 + 12 + 4 = *43*.

#k[E8.] Trocando a posição 2 (item 1) com a posição 6 (item 4): *7 4 6 3 2 1 5*.

#k[E9.] Decodificação:

#tab(4,
  [Item], [Peso], [Decisão], [Acumulado],
  [7], [7], [aceito], [7],
  [4], [6], [aceito], [13],
  [6], [5], [pulado (18 > 16)], [13],
  [3], [1], [aceito], [14],
  [2], [2], [aceito], [16],
  [1], [3], [pulado (19 > 16)], [16],
  [5], [4], [pulado (20 > 16)], [16],
)
Itens {7, 4, 3, 2}; valor 17 + 13 + 4 + 7 = *41*.

#k[E10.] Com 7 1 6 3 fixos no início, os 3 itens restantes (2, 4 e 5) podem vir em qualquer ordem: $3! = bold(6)$ permutações. Os quatro primeiros já somam 7 + 3 + 5 + 1 = 16 kg, então o decodificador pula todos os itens seguintes, seja qual for a ordem deles. As 6 permutações viram a mesma mochila {1, 3, 6, 7}, de valor 43.

== Parte F · Decidir e justificar

#k[F1.] (a) A binária tem $2^7 = 128$ cromossomos e a permutação tem $7! = 5040$. Com 60 itens a diferença fica enorme: $2^60 approx "1,2" dot 10^18$ contra $60! approx "8,3" dot 10^81$. (b) A binária gera mochilas inválidas (2 das 6 na população inicial) e depende de um λ bem escolhido; com λ = 1 o inválido I5 ficou em primeiro. A permutação com decodificador sempre produz uma mochila válida e dispensa a multa. (c) Em troca, a permutação é muito redundante: só no E10, 6 ordens diferentes dão a mesma mochila. Com 60 itens eu usaria a binária com λ igual à soma dos valores, como no D8. O espaço de busca é muito menor e cada cromossomo corresponde a uma única mochila, e com esse λ os inválidos nunca passam na frente de um válido.

#k[F2.] Com λ = 1 cada kg excedido custava só 1 ponto, enquanto I5 ganhava 2,6 pontos de valor por kg excedido em relação a I3 (13 pontos em 5 kg), então violar a restrição compensava.

#k[F3.] Último dígito do RA 241024684: $d = 4$. Gene $g = (4 mod 7) + 1 = 5$. Como o peso fica em 12 kg, o excesso é max(0, 12 − 16) = 0.
Filho 2′ = `1111100`; invertendo o gene 5 (de 1 para 0): *`1111000`*.

#tab(6,
  [Cromossomo], [Itens], [Peso (kg)], [Valor], [Aptidão], [Custo (λ = 8)],
  [`1111000`], [1, 2, 3, 4], [3 + 2 + 1 + 6 = 12], [10 + 7 + 4 + 13 = 34], [34 (12 ≤ 16)], [−34 + 8·0 = −34],
)
