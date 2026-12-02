"""Questões vindas do 'Plano de estudo' (exercícios P1–P10 e simulado relâmpago R1–R8). Contas conferidas por script."""
CEGA_TREE = """                    S
          2/        |1        \\4
         A          B           C
       3/ \\1      1/ \\6         |1
       D   H      E   F        G2*
      2|          |2
      G1*        G3*
(* = objetivo; números nas arestas = custos)"""

MM3_TREE = """                         ▲ A (MAX)
          a1/              a2|              \\a3
       ▼ B (MIN)         ▼ C (MIN)         ▼ D (MIN)
       /      \\          /      \\          /      \\
   ▲ B1      ▲ B2    ▲ C1      ▲ C2    ▲ D1      ▲ D2
   /  \\      /  \\    /  \\      /  \\    /  \\      /  \\
  3    5    6    9  1    2    0   -1  8    4    7    2"""

EXTRA = {
"agentes": [
 {"id":"pl-01","tipo":"aberta","dificuldade":"media",
  "enunciado":"(Plano · Exercício P1) Mundo do aspirador. A está SUJO, B está LIMPO, o robô começa em B. Ações: Direita, Esquerda, Aspirar, NoOp.\nReativo: se sujo, Aspirar; se em A, Direita; se em B, Esquerda.\nCom memória: igual, mas faz NoOp quando sabe que os dois quadrados estão limpos.\nM1 = soma dos quadrados limpos contados no fim de cada passo (depois da ação). M2 = M1 − nº de movimentos.\nSimule 6 passos dos dois agentes e calcule M1 e M2 de cada um.",
  "resposta":"Reativo: M1 = 11, 5 movimentos, M2 = 6. Com memória: M1 = 11, 1 movimento, M2 = 10.",
  "resolucao":"t | Percepção          | Reativo  | Limpos | Com memória | Limpos\n1 | [B, Limpo]         | Esquerda | 1      | Esquerda    | 1\n2 | [A, Sujo]          | Aspirar  | 2      | Aspirar     | 2\n3 | [A, Limpo]         | Direita  | 2      | NoOp        | 2\n4 | reativo [B, Limpo] | Esquerda | 2      | NoOp        | 2\n5 | reativo [A, Limpo] | Direita  | 2      | NoOp        | 2\n6 | reativo [B, Limpo] | Esquerda | 2      | NoOp        | 2\n\nReativo: M1 = 1+2+2+2+2+2 = 11; movimentos em t1, t3, t4, t5, t6 = 5; M2 = 11 − 5 = 6.\nCom memória: M1 = 11; movimentos = 1 (t1); M2 = 10. Ele viu B limpo em t1 e limpou A em t2, então sabe que está tudo limpo e para.\nMoral: com M1 os dois empatam; com M2 o com memória é mais racional. A medida define a racionalidade."},
 {"id":"pl-02","tipo":"aberta","dificuldade":"media",
  "enunciado":"(Plano · Exercício P2) Faça o PEAS e a classificação do ambiente de um robô aspirador doméstico real (tipo Roomba). Qual o tipo mínimo de agente? Justifique em uma linha.",
  "resposta":"Parcialmente observável, não determinístico, sequencial, dinâmico, contínuo, multiagente (sem competição). Tipo mínimo: baseado em modelo.",
  "resolucao":"P: % do chão limpo; tempo; bateria gasta; nenhuma batida forte nem queda de escada.\nE: cômodos, móveis, tapetes, escadas, pessoas, pets, base de carga.\nA: rodas, escovas, sucção, voltar à base.\nS: sensor de sujeira, para-choque, sensor de queda (escada), odômetro, sensor de bateria.\n\nParcialmente observável (não vê o resto da casa); não determinístico (roda patina, pet no caminho); sequencial; dinâmico (pessoas e pets se movem); contínuo; multiagente (pessoas e pets, mas não competem).\nTipo mínimo: baseado em modelo, porque precisa lembrar onde já limpou e onde está (ambiente parcialmente observável). Se escolher rotas eficientes considerando a bateria, sobe para baseado em utilidade."},
 {"id":"pl-r1","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Simulado relâmpago) Um agente de xadrez on-line com relógio: o ambiente é estático? Responda em uma linha.",
  "resposta":"Não. É semidinâmico.",
  "resolucao":"O tabuleiro não muda enquanto ele pensa, mas o tempo corre e o desempenho piora com a demora: isso é semidinâmico. Sem relógio seria estático."},
 {"id":"pl-r2","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Simulado relâmpago) Duas rotas levam o robô ao mesmo lugar; ele precisa pesar a chance de atraso e a urgência da entrega. Qual o tipo mínimo de agente?",
  "resposta":"Baseado em utilidade.",
  "resolucao":"Para o agente baseado em objetivos as duas rotas são iguais (o objetivo é binário: chegou ou não). Para ponderar risco e urgência é preciso uma utilidade (esperada)."},
],
"cega": [
 {"id":"pl-03","tipo":"aberta","dificuldade":"media",
  "enunciado":"(Plano · Exercício P3, o mais importante do bloco) Na árvore, os números nas arestas são custos. Objetivos: G1, G2, G3.\nConvenções: filhos examinados da esquerda para a direita; teste de objetivo na RETIRADA; empate: sai quem entrou antes.\nPara largura, profundidade e custo uniforme: em que ordem os nós saem da fronteira, qual objetivo é encontrado e com que custo?",
  "figura":CEGA_TREE,
  "resposta":"Largura: S, A, B, C, D, H, E, F, G2 → G2, custo 5. Profundidade: S, A, D, G1 → G1, custo 7. Custo uniforme: S, B, A, E, H, C, G3 → G3, custo 4.",
  "resolucao":"Largura (fila): S, A, B, C, D, H, E, F, G2. Acha G2 (o mais raso, nível 2), custo 4 + 1 = 5.\nProfundidade (pilha): S, A, D, G1. Mergulha no ramo da esquerda. Acha G1, custo 2 + 3 + 2 = 7.\n\nCusto uniforme:\nRetirado | Fronteira depois (por g)\nS0       | [B1, A2, C4]\nB1       | [A2, E2, C4, F7]        (A e E empatam: A entrou antes)\nA2       | [E2, H3, C4, D5, F7]\nE2       | [H3, C4, G3(4), D5, F7] (C4 entrou antes de G3(4))\nH3       | [C4, G3(4), D5, F7]     (H é folha)\nC4       | [G3(4), D5, G2(5), F7]\nG3(4)    | objetivo retirado: S → B → E → G3, custo 4\n\nMoral: largura acha o mais raso, profundidade o primeiro do ramo da esquerda, custo uniforme o mais barato."},
 {"id":"pl-04","tipo":"aberta","dificuldade":"media",
  "enunciado":"(Exemplo do artigo) Mapa de rotas: S–A custa 5, S–B custa 2, B–C custa 3, C–G custa 2, A–G custa 5. Busca de custo uniforme de S até G, teste de objetivo na retirada, empate: quem entrou antes.\n(a) Preencha a tabela retirado | fronteira.\n(b) Caminho e custo.\n(c) O que aconteceria se o objetivo fosse testado na geração?",
  "resposta":"(b) S → B → C → G, custo 7. (c) Pararia ao gerar G a partir de A, com custo 10 (errado).",
  "resolucao":"Retirado | Fronteira por g\nS0       | [B2, A5]\nB2       | [A5, C5]\nA5       | [C5, G10]   ← G apareceu, mas não para\nC5       | [G7]        ← caminho por C chega com 7 < 10\nG7       | objetivo retirado\n\n(c) Testando na geração, G10 seria aceito assim que gerado, perdendo o caminho de custo 7. Por isso a UCS testa na retirada."},
 {"id":"pl-r3","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Simulado relâmpago) Por que a busca de custo uniforme testa o objetivo na retirada e não na geração? Uma linha.",
  "resposta":"Porque um caminho mais barato até o objetivo pode aparecer depois.",
  "resolucao":"Quando o objetivo sai da fila de prioridade, nenhum nó na fronteira tem g menor, logo nenhum caminho mais barato ficou para trás. No mapa de rotas, G10 aparece antes, mas G7 sai primeiro."},
],
"astar": [
 {"id":"pl-05","tipo":"aberta","dificuldade":"media",
  "enunciado":"(Plano · Exercício P4) Quebra-cabeça de 8 peças. Objetivo: 1 2 3 / 8 _ 4 / 7 6 5. A vazia não conta em h. Os filhos são gerados movendo a vazia na ordem E, D, S, I (esquerda, direita, superior, inferior). Custo de cada movimento = 1.\n(a) Calcule h1 e h2 do estado inicial.\n(b) Gere os filhos e calcule g, h1 e h2 de cada um.\n(c) Qual filho o A* com h2 expande a seguir? E a gulosa (com h2)?\n(d) Qual é a solução encontrada pelo A*?",
  "figura":"estado inicial     objetivo\n  2 8 3            1 2 3\n  1 6 4            8 _ 4\n  7 _ 5            7 6 5",
  "resposta":"(a) h1 = 4, h2 = 5. (b) E: h1 5, h2 6; D: h1 5, h2 6; S: h1 3, h2 4 (todos g = 1). (c) Os dois expandem S (f = 5; h = 4). (d) Vazia: S, S, E, I, D, custo 5.",
  "resolucao":"(a) Fora do lugar: 2, 8, 1, 6 → h1 = 4.\nManhattan: 2 em (0,0)→(0,1) = 1; 8 em (0,1)→(1,0) = 2; 1 em (1,0)→(0,0) = 1; 6 em (1,1)→(2,1) = 1; o resto 0 → h2 = 5.\n\n(b) A vazia está embaixo no meio (borda) → 3 filhos (não dá para ir para baixo):\nE: 2 8 3 / 1 6 4 / _ 7 5   g=1  h1=5  h2=6  f(h2)=7\nD: 2 8 3 / 1 6 4 / 7 5 _   g=1  h1=5  h2=6  f(h2)=7\nS: 2 8 3 / 1 _ 4 / 7 6 5   g=1  h1=3  h2=4  f(h2)=5\n\n(c) A* com h2 expande S (f = 1 + 4 = 5, o menor). A gulosa também (h = 4, o menor).\n\n(d) Vazia: S, S, E, I, D, custo 5. Com h2 o A* expande só os 5 nós do caminho; com h1 expande 6 (num empate em f = 5 expande antes 2 8 3 / _ 1 4 / 7 6 5, que entrou primeiro). Isso mostra h2 ajudando mais que h1."},
 {"id":"pl-06","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Plano · Exercício P5) A fronteira tem 4 nós com (g, h): P = (2, 4), Q = (3, 2), R = (1, 5), T = (5, 1). Qual sai a seguir no custo uniforme, na gulosa e no A*?",
  "resposta":"Custo uniforme: R. Gulosa: T. A*: Q.",
  "resolucao":"Custo uniforme: menor g → R (g = 1).\nGulosa: menor h → T (h = 1).\nA*: f = P 6, Q 5, R 6, T 6 → Q (f = 5)."},
 {"id":"pl-07","tipo":"aberta","dificuldade":"media",
  "enunciado":"(Plano · Exercício P6) Mapa de rotas: S–A 5, S–B 2, B–C 3, C–G 2, A–G 5. Heurística do artigo: h(S) = 6, h(A) = 3, h(B) = 4, h(C) = 2, h(G) = 0, e o A* acha S → B → C → G com custo 7.\nAgora troque h(C) de 2 para 6 (o custo real de C até G é 2). Simule o A* (teste na retirada). O que ele devolve? Por quê?",
  "resposta":"Devolve S → A → G com custo 10 (não ótimo), porque h(C) = 6 > h*(C) = 2: a heurística deixou de ser admissível.",
  "resolucao":"S → Abertos [B (2+4=6), A (5+3=8)]\nSai B → [A 8, C (5+6=11)]\nSai A → [G (10+0=10), C 11]\nSai G com custo 10: errado! O caminho ótimo custa 7.\nA heurística superestima em C (6 > 2), então não é admissível e a garantia de otimalidade some."},
 {"id":"pl-r4","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Simulado relâmpago) h(n) = 2 × Manhattan é admissível no 8-peças? Justifique com um contraexemplo.",
  "resposta":"Não. Superestima.",
  "resolucao":"Um estado a 1 movimento do objetivo tem Manhattan 1, então h = 2 > 1 = h*. Uma heurística admissível nunca pode passar do custo real."},
 {"id":"pl-r5","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Simulado relâmpago) Estado 7 2 3 / 8 _ 4 / 5 6 1; objetivo 1 2 3 / 8 _ 4 / 7 6 5; a vazia não conta. Calcule h1 e h2.",
  "figura":"estado      objetivo\n7 2 3       1 2 3\n8 _ 4       8 _ 4\n5 6 1       7 6 5",
  "resposta":"h1 = 3, h2 = 8.",
  "resolucao":"Fora do lugar: 7, 5, 1 → h1 = 3.\n7: (0,0)→(2,0) = 2; 5: (2,0)→(2,2) = 2; 1: (2,2)→(0,0) = 4; as demais 0 → h2 = 8."},
],
"adv": [
 {"id":"pl-08","tipo":"aberta","dificuldade":"media",
  "enunciado":"(Plano · Exercício P7, do artigo) Raiz A é MAX; B, C, D são MIN. Folhas: B = 4, 10, 8 · C = 9, 7, 6 · D = 5, 12, 3. Filhos da esquerda para a direita; poda quando α ≥ β.\n(a) Valor da raiz e jogada.\n(b) Quais folhas são podadas?\n(c) Quando e por quê?",
  "figura":"                ▲ A\n       a1/      a2|      \\a3\n     ▼ B        ▼ C        ▼ D\n    / | \\      / | \\      / | \\\n   4 10  8    9  7  6    5 12  3",
  "resposta":"(a) A = 6, jogada a2 (ramo C). (b) Podadas 12 e 3 (7 folhas avaliadas). (c) Logo depois da folha 5 em D.",
  "resolucao":"B = min(4,10,8) = 4 → na raiz α = 4.\nC recebe α = 4: folhas 9, 7, 6; β nunca fica ≤ 4 → nada podado em C; C = 6 → α = 6.\nD recebe α = 6: primeira folha 5 → β = 5 ≤ α = 6 → poda 12 e 3.\n(a) A = max(4, 6, ≤5) = 6, jogada a2.\n(c) D vale no máximo 5, e MAX já garante 6 em C; as folhas restantes não podem mudar a decisão.\nPegadinha: não há poda no ramo do meio, só porque teve no exemplo do livro."},
 {"id":"pl-09","tipo":"aberta","dificuldade":"dificil",
  "enunciado":"(Plano · Exercício P8, 3 níveis) A raiz é MAX, o 2º nível é MIN, o 3º nível é MAX, depois vêm as folhas. Filhos da esquerda para a direita; poda quando α ≥ β.\n(a) Calcule o Minimax e escolha a jogada.\n(b) Aplique a alfa-beta: quais folhas são podadas? Justifique cada corte.",
  "figura":MM3_TREE,
  "resposta":"(a) Raiz = 7, jogada a3 (D). (b) Podadas: 9 (em B2), 0 e −1 (C2 inteiro). Avaliadas 9 das 12 folhas.",
  "resolucao":"Minimax: B1 = max(3,5) = 5, B2 = 9, C1 = 2, C2 = 0, D1 = 8, D2 = 7. B = min(5,9) = 5, C = min(2,0) = 0, D = min(8,7) = 7. Raiz = max(5,0,7) = 7 → a3.\n\nAlfa-beta:\nB1 (α=−∞, β=+∞): vê 3 e 5 → B1 = 5. Em B: β = 5.\nB2 recebe α=−∞, β=5. Vê 6 → α = 6 ≥ β = 5 → poda a folha 9 (B2 vale pelo menos 6; MIN em B já tem 5 e nunca deixaria ir para B2). B = 5. Na raiz: α = 5.\nC recebe α = 5. C1 (α=5, β=+∞) vê 1 e 2 → C1 = 2. Em C: β = 2 ≤ α = 5 → poda C2 inteiro (folhas 0 e −1): C vale no máximo 2, e MAX já tem 5.\nD recebe α = 5. D1 vê 8 e 4 → D1 = 8, β = 8. D2 (α=5, β=8) vê 7 → α = 7 < 8, não poda; vê 2 → D2 = 7. D = min(8,7) = 7.\nRaiz = max(5, ≤2, 7) = 7, jogada a3."},
 {"id":"pl-r6","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Simulado relâmpago) A poda alfa-beta pode mudar a jogada escolhida pelo Minimax? Uma linha.",
  "resposta":"Não.",
  "resolucao":"A alfa-beta dá exatamente o mesmo valor e a mesma jogada do Minimax; só deixa de olhar ramos que não podem mudar a decisão. A ordem dos filhos muda quanto se poda, não o resultado."},
],
"ag": [
 {"id":"pl-10","tipo":"aberta","dificuldade":"dificil",
  "enunciado":"(Plano · Exercício P9, geração completa) Maximizar f(x) = x², x inteiro de 0 a 31 (5 bits). População: 01101, 11000, 01000, 10011.\n(a) Decodifique e calcule a aptidão.\n(b) Monte a roleta (probabilidades e faixas acumuladas).\n(c) Sorteios r = 0,10; 0,55; 0,70; 0,30. Quem é escolhido?\n(d) Pares: (1º, 2º) com corte após o gene 4 e (3º, 4º) com corte após o gene 2. Gere os filhos.\n(e) Mutação no gene 2 do 3º filho.\n(f) Compare média e melhor antes e depois.",
  "resposta":"Escolhidos: 01101, 11000, 10011, 11000. Filhos: 01100, 11001, 10000, 11011; após mutação 11000. Média 292,5 → 518,5; melhor 576 → 729.",
  "resolucao":"Indivíduo | x  | f = x² | p = f/Σf | Faixa acumulada\n01101     | 13 | 169    | 0,144    | [0,000 ; 0,144)\n11000     | 24 | 576    | 0,492    | [0,144 ; 0,637)\n01000     | 8  | 64     | 0,055    | [0,637 ; 0,691)\n10011     | 19 | 361    | 0,309    | [0,691 ; 1,000)\nΣ = 1170 · média 292,5 · melhor 576\n\n(c) 0,10 → 01101 · 0,55 → 11000 · 0,70 → 10011 · 0,30 → 11000. O 11000 saiu duas vezes e o 01000 nenhuma: é a seleção agindo.\n(d) Par 1: 0110|1 × 1100|0 → 01100 (12 → 144) e 11001 (25 → 625).\nPar 2: 10|011 × 11|000 → 10000 (16 → 256) e 11011 (27 → 729).\n(e) 3º filho 10000, gene 2 vira 1 → 11000 (24 → 576).\n(f) Nova população: 144, 625, 576, 729 → Σ = 2074, média 518,5 (antes 292,5), melhor 729 (antes 576)."},
 {"id":"pl-11","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Plano · Exercício P10) Decodificação: x = mín + posição × (máx − mín)/(2^b − 1).\n(a) Com 4 bits no intervalo [0, 3], quanto vale 1011?\n(b) Com 3 bits em [−1; 0,5], quanto vale 101?",
  "resposta":"(a) 2,2. (b) ≈ 0,07.",
  "resolucao":"(a) 1011 = 11; x = 0 + 11 × 3/15 = 2,2.\n(b) 101 = 5; x = −1 + 5 × 1,5/7 = −1 + 1,071 ≈ 0,07."},
 {"id":"pl-r7","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Simulado relâmpago) Aptidões 10, 30, 60. Sorteio r = 0,35. Quem é escolhido na roleta?",
  "resposta":"O 2º indivíduo (aptidão 30).",
  "resolucao":"Σ = 100. Faixas: [0; 0,1), [0,1; 0,4), [0,4; 1). 0,35 cai na 2ª faixa."},
 {"id":"pl-r8","tipo":"aberta","dificuldade":"facil",
  "enunciado":"(Simulado relâmpago) Com p_m = 0, o melhor indivíduo para de melhorar por volta da geração 40. Por quê?",
  "resposta":"A população perdeu a diversidade (virou clones).",
  "resolucao":"Cruzar clones gera clones, e sem mutação nada introduz genes novos: é a convergência prematura."},
],
}
