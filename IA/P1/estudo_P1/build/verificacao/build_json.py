import json
T="Algoritmos genéticos"
DEC="Decodificação: x = mín + posição·(máx − mín)/(2^b − 1), com posição = valor decimal dos bits (bit mais significativo à esquerda)."
ROL="Roleta: p_i = f_i/Σf; cada indivíduo ocupa o intervalo (acumulada anterior, acumulada própria]; para cada r, escolha o primeiro indivíduo cuja acumulada é ≥ r."
Q=[]
def add(**k):
    d={"id":k["id"],"tema":T,"tipo":k["tipo"],"dificuldade":k["dif"],"enunciado":k["enun"]}
    if "fig" in k: d["figura"]=k["fig"]
    if k["tipo"]=="multipla": d["opcoes"]=k["op"]; d["correta"]=k["c"]
    d["resposta"]=k["resp"]; d["resolucao"]=k["res"]; Q.append(d)

add(id="ga-01",tipo="multipla",dif="facil",
enun="A maioria das mutações piora o indivíduo. Então, para que serve a mutação num algoritmo genético?",
op=["Para nada de importante: é um resquício da analogia biológica.",
"Para acelerar a convergência da população.",
"Para manter a diversidade e permitir descobrir o que nenhum pai tinha.",
"Para consertar os filhos que ficaram acima do limite de peso."],c=2,
resp="(C) Manter a diversidade e criar características que nenhum pai tinha.",
res="ConcepTest 2 da aula.\nSem mutação a população vira clones (~geração 33 na van) e cruzar clones só gera clones: a busca para em ~80% do ótimo.\n(B) é o contrário: sem mutação converge MAIS rápido, e pior (convergência prematura).\n(D) é reparo, outro operador.\n(A): o experimento mostra 80% sem mutação contra 97,8% com p_m = 1/L.")

add(id="ga-02",tipo="multipla",dif="facil",
enun="Num AG, x2 ∈ [1, 10] é codificado com 3 bits. O cromossomo tem o bloco 110 para x2, que decodifica em x2 ≈ 8,71, e f(x) = 1,39. Qual afirmação está correta?",
op=["110 é o fenótipo e 8,71 é o genótipo.",
"110 é o genótipo; 8,71 é o fenótipo; a seleção julga apenas a aptidão f(x).",
"A seleção compara os bits dos indivíduos diretamente.",
"Cruzamento e mutação atuam sobre o fenótipo (os valores reais)."],c=1,
resp="(B)",
res="Genótipo = o que está escrito (bits, 110). Fenótipo = o que aparece no problema (x2 = 8,71). A decodificação (a régua) traduz um no outro.\nCruzamento e mutação mexem nos bits (genótipo); a seleção olha só a nota f(x).\nSlides: \"Na natureza, a seca julgou o bico, não o DNA. No AG, a seleção julga a nota, não os bits.\"")

add(id="ga-03",tipo="multipla",dif="media",
enun="Um AG usa elitismo com e = 2 (os 2 melhores passam intactos), torneio, cruzamento p_c = 0,9 e mutação. Qual afirmação é verdadeira?",
op=["A melhor aptidão da população nunca piora de uma geração para a seguinte, mas a aptidão média pode piorar.",
"A aptidão média nunca piora, porque os piores são eliminados.",
"Com elitismo não é preciso mutação, pois o melhor já está garantido.",
"Quanto maior e, melhor: com e = N o AG converge mais rápido para o ótimo."],c=0,
resp="(A)",
res="A elite é copiada sem passar por cruzamento nem mutação, então o melhor nunca se perde: a curva do 'melhor' não desce.\nA média inclui os filhos novos, que podem ser ruins ou inválidos: ela pode cair.\n(C) Elitismo não cria diversidade; sem mutação há convergência prematura.\n(D) Com e = N todos passam intactos, não nascem filhos e a população nunca muda; e alto demais é convergência prematura 'por outro caminho'.")

add(id="ga-04",tipo="multipla",dif="media",
enun="Um aluno roda o AG da van com p_m = 0 e torneio com k = 10. Depois de poucas gerações, a aptidão média fica colada na melhor e nenhuma das duas melhora mais, longe do ótimo. Qual é o diagnóstico e o ajuste?",
op=["O AG achou o ótimo; basta parar.",
"Convergência prematura: a população virou quase clones. Aumentar a mutação e/ou diminuir k.",
"Muitos indivíduos inválidos; aumentar k para selecionar melhor.",
"A função de aptidão ficou constante; trocar a semente."],c=1,
resp="(B) Convergência prematura: mais mutação (p_m ≈ 1/L) e torneio menor (k = 2 ou 3).",
res="'Média colada no melhor' é o termômetro de clones (slides).\nk grande = pressão seletiva alta = converge rápido e perde diversidade (k = 10 chegou a só 87,9% do ótimo; k = 2, 97,8%).\nSem mutação nada introduz genes novos; cruzar clones devolve clones.\n(A): parou de melhorar não é chegar ao ótimo. (C): inválidos dariam média MUITO abaixo do melhor, e aumentar k piora. (D): a função não muda; o que fica constante são os valores numa população de clones.")

add(id="ga-05",tipo="multipla",dif="media",
enun="Sobre seleção por roleta e por torneio, qual afirmação está correta?",
op=["A roleta funciona com qualquer aptidão, inclusive negativa.",
"No torneio, a chance de vencer depende de QUANTO um indivíduo é melhor que o outro.",
"A roleta é sensível à escala: um indivíduo com aptidão muito maior domina os sorteios, e aptidões próximas recebem chances quase iguais; ela exige aptidões não negativas.",
"Um indivíduo com aptidão 0 tem a mesma chance que os outros na roleta."],c=2,
resp="(C)",
res="Roleta: p_i = f_i/Σf. Se um tem 1000 e os demais 25, ele leva > 90% dos sorteios; com 23, 25 e 24 as chances ficam ~0,32/0,35/0,33 (mal distingue).\nAptidão negativa daria 'fatia negativa' → some uma constante (no lab: f(x) + 2) ou use torneio.\nTorneio só compara quem é melhor, não por quanto: imune à escala e ao sinal.\nAptidão 0 = fatia vazia = nunca escolhido na roleta.")

add(id="ga-06",tipo="multipla",dif="facil",
enun="Uma variável x ∈ [1, 10] é codificada com 3 bits. Um colega decodificou com x = mín + posição·(máx − mín)/2^b. Qual é o efeito desse erro?",
op=["Nenhum: 2^b e 2^b − 1 dão o mesmo valor.",
"A fila 111 não chega ao máximo: dá 1 + 7·9/8 = 8,875 em vez de 10.",
"A fila 000 passa a valer 0 em vez de 1.",
"O passo fica maior que o correto."],c=1,
resp="(B) Com 2^b no denominador a última marca nunca alcança o máx.",
res="Com b bits há 2^b marcas e 2^b − 1 espaços entre mín e máx.\nCerto: passo = 9/7 ≈ 1,29 e 111 (posição 7) → 1 + 7·9/7 = 10 = máx.\nErrado: passo = 9/8 = 1,125 (menor, não maior) e 111 → 8,875.\n(C) é o OUTRO erro comum (esquecer o mín).")

add(id="ga-07",tipo="aberta",dif="facil",
enun="Maximizar f(x) = x² + 1, com x ∈ [−1, 2] codificado com 4 bits.\n"+DEC+"\n(a) Qual é o tamanho do passo?\n(b) Decodifique 0101, 1010, 0111 e 1100 e calcule f de cada um.\n(c) Que cromossomo dá x = máx? E x = mín?",
resp="(a) 0,2. (b) 0101→x=0,0 (f=1); 1010→x=1,0 (f=2); 0111→x=0,4 (f=1,16); 1100→x=1,4 (f=2,96). (c) 1111 = 2; 0000 = −1.",
res="(a) passo = (2 − (−1))/(2^4 − 1) = 3/15 = 0,2.\n(b)\n| bits | posição | x = −1 + pos·0,2 | f = x²+1 |\n| 0101 | 4+1 = 5 | −1 + 1,0 = 0,0 | 1 |\n| 1010 | 8+2 = 10 | −1 + 2,0 = 1,0 | 2 |\n| 0111 | 4+2+1 = 7 | −1 + 1,4 = 0,4 | 1,16 |\n| 1100 | 8+4 = 12 | −1 + 2,4 = 1,4 | 2,96 |\n(c) 1111 (posição 15) → −1 + 15·0,2 = 2 (máx); 0000 → −1 (mín). Conferência: as pontas da régua sempre batem.")

add(id="ga-08",tipo="aberta",dif="media",
enun="Maximizar f(x1, x2) = x1 − x2². O cromossomo tem 6 bits: os 3 primeiros codificam x1 ∈ [0, 7] e os 3 últimos codificam x2 ∈ [−2; 1,5].\n"+DEC+"\n(a) Calcule o passo de cada variável.\n(b) Decodifique e avalie: C1 = 101110, C2 = 011010, C3 = 110100.\n(c) Qual é o melhor?",
resp="(a) x1: 1; x2: 0,5. (b) C1: x1=5, x2=1, f=4; C2: x1=3, x2=−1, f=2; C3: x1=6, x2=0, f=6. (c) C3.",
res="(a) x1: 7/(2^3−1) = 7/7 = 1. x2: (1,5 − (−2))/7 = 3,5/7 = 0,5.\n(b) Separe os blocos!\n| crom. | bloco x1 | x1 | bloco x2 | x2 = −2 + pos·0,5 | f = x1 − x2² |\n| 101110 | 101 = 5 | 5 | 110 = 6 | −2 + 3 = 1 | 5 − 1 = 4 |\n| 011010 | 011 = 3 | 3 | 010 = 2 | −2 + 1 = −1 | 3 − 1 = 2 |\n| 110100 | 110 = 6 | 6 | 100 = 4 | −2 + 2 = 0 | 6 − 0 = 6 |\n(c) C3 (f = 6). Repare que a mesma fila (ex.: 110) vale 6 em x1 e 1 em x2: os bits dão a posição, a régua de cada variável dá o valor.")

add(id="ga-09",tipo="aberta",dif="media",
enun="Uma população tem 5 indivíduos com as aptidões abaixo.\n"+ROL+"\n(a) Preencha a tabela (Σf, p_i, acumulada).\n(b) Quem é selecionado com r = 0,10; 0,55; 0,62; 0,95?\n(c) Em 5 sorteios, quantas cópias de I2 se esperam?",
fig="Ind. | f  | p | acumulada\nI1   | 12 |   |\nI2   | 30 |   |\nI3   |  6 |   |\nI4   | 24 |   |\nI5   |  8 |   |",
resp="(a) Σf = 80; p = 0,15 / 0,375 / 0,075 / 0,30 / 0,10; acum. = 0,15 / 0,525 / 0,60 / 0,90 / 1,00. (b) I1, I3, I4, I5. (c) 1,875.",
res="(a) Σf = 12 + 30 + 6 + 24 + 8 = 80.\n| Ind. | f | p = f/80 | acumulada | intervalo |\n| I1 | 12 | 0,15 | 0,15 | (0; 0,15] |\n| I2 | 30 | 0,375 | 0,525 | (0,15; 0,525] |\n| I3 | 6 | 0,075 | 0,60 | (0,525; 0,60] |\n| I4 | 24 | 0,30 | 0,90 | (0,60; 0,90] |\n| I5 | 8 | 0,10 | 1,00 | (0,90; 1] |\n(b) 0,10 ≤ 0,15 → I1. 0,55: > 0,525 e ≤ 0,60 → I3. 0,62: > 0,60 e ≤ 0,90 → I4. 0,95 → I5.\nNote: I2, o melhor, não saiu nenhuma vez nesses 4 sorteios; a roleta é estocástica.\n(c) N·p = 5 · 0,375 = 1,875 cópias.")

add(id="ga-10",tipo="aberta",dif="media",
enun="Os valores de f(x) de 4 indivíduos são: I1 = −2, I2 = 6, I3 = 2, I4 = 10. Para usar a roleta, o enunciado define aptidão = f(x) + 4.\n"+ROL+"\n(a) Por que não usar f(x) diretamente?\n(b) Monte a tabela da roleta.\n(c) Quem sai com r = 0,05; 0,40; 0,37; 0,80?\n(d) Se fosse torneio (k = 2, vence a maior aptidão), somar 4 mudaria o vencedor de I1 × I3?",
resp="(a) f negativa daria probabilidade negativa. (b) aptidões 2, 10, 6, 14; Σ = 32; p = 0,0625 / 0,3125 / 0,1875 / 0,4375; acum. = 0,0625 / 0,375 / 0,5625 / 1. (c) I1, I3, I2, I4. (d) Não: I3 vence de qualquer forma.",
res="(a) Na roleta p_i = f_i/Σf; com f = −2 a fatia de I1 seria negativa. A roleta exige aptidões não negativas (no lab: 'aptidão usada na roleta = f(x) + 2').\n(b) Aptidões: −2+4 = 2; 6+4 = 10; 2+4 = 6; 10+4 = 14. Σ = 32.\n| Ind. | apt. | p | acumulada |\n| I1 | 2 | 2/32 = 0,0625 | 0,0625 |\n| I2 | 10 | 0,3125 | 0,375 |\n| I3 | 6 | 0,1875 | 0,5625 |\n| I4 | 14 | 0,4375 | 1,0000 |\n(c) 0,05 ≤ 0,0625 → I1. 0,40 ∈ (0,375; 0,5625] → I3. 0,37 ∈ (0,0625; 0,375] → I2. 0,80 → I4.\n(d) Não. O torneio só compara quem é maior: 2 > −2 e 6 > 2, vence I3 nos dois casos.")

add(id="ga-11",tipo="aberta",dif="facil",
enun="Cruzamento de um ponto: filho 1 = início do pai 1 + final do pai 2; filho 2 = início do pai 2 + final do pai 1.\n(a) Pai 1 = 10110011, pai 2 = 01001110, corte após o bit 5.\n(b) Pai 3 = 11100001, pai 4 = 00011110, corte após o bit 3.\n(c) O que acontece se os dois pais forem iguais?",
resp="(a) 10110110 e 01001011. (b) 11111110 e 00000001. (c) Os filhos são cópias dos pais.",
res="(a) 10110|011 e 01001|110 → filho 1 = 10110 + 110 = 10110110; filho 2 = 01001 + 011 = 01001011.\n(b) 111|00001 e 000|11110 → filho 3 = 111 + 11110 = 11111110; filho 4 = 000 + 00001 = 00000001.\n(c) O cruzamento só remistura bits, não inventa nenhum: pais iguais → filhos iguais. Por isso, sem mutação, uma população de clones fica parada.")

add(id="ga-12",tipo="aberta",dif="media",
enun="Maximizar f(x) = x·(7 − x), com x ∈ [0; 6,2] codificado com 5 bits.\n"+DEC+"\nUm filho saiu do cruzamento como 01101. A mutação inverte os bits 1 e 5 (contando da esquerda, a partir de 1).\n(a) Decodifique e avalie o filho antes da mutação.\n(b) Escreva o filho mutado, decodifique e avalie. A mutação melhorou?\n(c) Com p_m = 1/L, quantos bits se espera mutar por filho?",
resp="(a) posição 13, x = 2,6, f = 11,44. (b) 11100, posição 28, x = 5,6, f = 7,84: piorou. (c) 1 bit.",
res="passo = 6,2/(2^5 − 1) = 6,2/31 = 0,2.\n(a) 01101 = 8 + 4 + 1 = 13 → x = 13·0,2 = 2,6 → f = 2,6·4,4 = 11,44.\n(b) bit 1: 0→1; bit 5: 1→0 → 11100 = 16 + 8 + 4 = 28 → x = 5,6 → f = 5,6·1,4 = 7,84. Piorou (11,44 → 7,84).\nIsso é normal: a maioria das mutações piora; ela existe para manter a diversidade.\n(c) L = 5, p_m = 1/5 → L·p_m = 1 bit por filho, em média.")

add(id="ga-13",tipo="aberta",dif="media",
enun="Mochila de no máximo 16 kg (itens do Exercício AG02). Gene i = 1 se o item i vai (ordem 1 a 7).\nAptidão (regra do 0): se peso ≤ 16 kg, aptidão = soma dos valores; senão, 0.\n(a) Complete a tabela com as parcelas.\n(b) Aptidão média.\n(c) Torneios k = 2 (vence a maior aptidão): T1 = M4 × M1, T2 = M2 × M3. Vencedores?\n(d) Cruzamento de um ponto após o gene 4: filho 1 = início do vencedor de T1 + final do vencedor de T2; filho 2 = o contrário. Escreva e avalie os filhos.",
fig="Item:   1   2   3   4   5   6   7\nPeso:   3   2   1   6   4   5   7\nValor: 10   7   4  13   8  12  17\n\nM1 = 1010010\nM2 = 0011001\nM3 = 1100101\nM4 = 0101011",
resp="(a) M1 26; M2 34; M3 42 (16 kg, válida); M4 0 (20 kg). (b) 25,5. (c) M1 e M3. (d) F1 = 1010101 (15 kg, 39); F2 = 1100010 (10 kg, 29).",
res="(a)\n| Ind. | itens | peso | valor | cabe? | apt. |\n| M1 1010010 | 1,3,6 | 3+1+5 = 9 | 10+4+12 = 26 | sim | 26 |\n| M2 0011001 | 3,4,7 | 1+6+7 = 14 | 4+13+17 = 34 | sim | 34 |\n| M3 1100101 | 1,2,5,7 | 3+2+4+7 = 16 | 10+7+8+17 = 42 | sim (= 16) | 42 |\n| M4 0101011 | 2,4,6,7 | 2+6+5+7 = 20 | 7+13+12+17 = 49 | não | 0 |\nAuditoria: nº de itens = nº de 1s. Peso igual a 16 é válido (≤).\n(b) (26 + 34 + 42 + 0)/4 = 102/4 = 25,5.\n(c) T1: M4 (0) × M1 (26) → M1. T2: M2 (34) × M3 (42) → M3.\n(d) M1 = 1010|010, M3 = 1100|101.\nF1 = 1010 + 101 = 1010101: itens 1,3,5,7; 3+1+4+7 = 15 kg; 10+4+8+17 = 39.\nF2 = 1100 + 010 = 1100010: itens 1,2,6; 3+2+5 = 10 kg; 10+7+12 = 29.\nM4 tinha o maior valor (49), mas pela regra do 0 não deixa filhos.")

add(id="ga-14",tipo="aberta",dif="dificil",
enun="Mesma mochila (16 kg) e população da questão anterior, mais M5 = 1111001. Agora usa-se custo = −valor + λ·excesso, com excesso = max(0, peso − 16). Menor custo é melhor.\n(a) Calcule peso, excesso e valor de M5.\n(b) Com λ = 1, calcule o custo dos 5 indivíduos. Quem tem o menor custo? É aceitável?\n(c) Para cada inválido, monte a inequação 'custo do inválido > custo do melhor válido' e ache o menor λ inteiro que vale para todos. Qual inválido dita a multa?\n(d) Um colega escreveu custo = −valor − λ·excesso com λ = 4. Quem vence? O que isso revela?\n(e) Qual seria o λ 'seguro', que funciona em qualquer população?",
fig="Item:   1   2   3   4   5   6   7\nPeso:   3   2   1   6   4   5   7\nValor: 10   7   4  13   8  12  17\n\nM1 = 1010010  ( 9 kg, valor 26)\nM2 = 0011001  (14 kg, valor 34)\nM3 = 1100101  (16 kg, valor 42)\nM4 = 0101011  (20 kg, valor 49)\nM5 = 1111001",
resp="(a) 19 kg, excesso 3, valor 51. (b) −26, −34, −42, −45, −48: M5 (inválida, inaceitável). (c) M4: λ > 1,75; M5: λ > 3 → λ = 4; quem dita é M5. (d) M4 (−65): o sinal premia o excesso. (e) λ = 71.",
res="(a) M5: itens 1,2,3,4,7; peso 3+2+1+6+7 = 19 → excesso 3; valor 10+7+4+13+17 = 51.\n(b) λ = 1:\n| Ind. | valor | excesso | custo |\n| M1 | 26 | 0 | −26 |\n| M2 | 34 | 0 | −34 |\n| M3 | 42 | 0 | −42 |\n| M4 | 49 | 4 | −49 + 4 = −45 |\n| M5 | 51 | 3 | −51 + 3 = −48 |\nMenor custo: M5 (19 kg), que não fecha a mochila: a multa existe mas é barata.\n(c) Melhor válido: M3 (−42).\nM4: −49 + 4λ > −42 ⇒ 4λ > 7 ⇒ λ > 1,75.\nM5: −51 + 3λ > −42 ⇒ 3λ > 9 ⇒ λ > 3 (com λ = 3, empate −42 = −42).\nAs duas: λ > 3 ⇒ menor inteiro λ = 4 (custos: M4 = −33, M5 = −39, M3 = −42 vence).\nDita a multa M5: ganha 9 pontos com 3 kg (3 por kg); M4 ganha 7 com 4 kg (1,75 por kg). Quem manda é quem viola por pouco e ganha muito.\n(d) −valor − 4·excesso: M4 = −49 − 16 = −65; M5 = −51 − 12 = −63; M3 = −42. Vence M4, que mais estoura: o sinal trocado premia o excesso. A multa tem de SOMAR no custo.\n(e) λ = soma de todos os valores = 10+7+4+13+8+12+17 = 71: todo inválido tem excesso ≥ 1 e custo ≥ −71 + 71 = 0, enquanto toda carga válida não vazia tem custo < 0.")

add(id="ga-15",tipo="aberta",dif="dificil",
enun="GERAÇÃO COMPLETA 1. Maximizar f(x) = x·(8 − x), x ∈ [0; 7,5], 4 bits.\n"+DEC+"\n"+ROL+"\nNúmeros sorteados, nesta ordem: r = 0,25; 0,81; 0,70; 0,40. Os dois primeiros selecionados formam o casal 1; os dois últimos, o casal 2.\nCruzamento de um ponto após o bit 2 (filho 1 = início do 1º pai do casal + final do 2º; filho 2 = o contrário; casal 2 gera filhos 3 e 4).\nMutação: bit 3 do filho 2 e bit 2 do filho 4.\n(a) Decodifique e avalie. (b) Tabela da roleta. (c) Selecionados. (d) Filhos. (e) Mutação. (f) Nova população: aptidão média e melhor, comparando com a geração 0.",
fig="Ind. | cromossomo\nA    | 1010\nB    | 0010\nC    | 1000\nD    | 1100",
resp="(a) A: x=5, f=15; B: x=1, f=7; C: x=4, f=16; D: x=6, f=12 (Σ=50, média 12,5). (b) p = 0,30/0,14/0,32/0,24; acum. 0,30/0,44/0,76/1,00. (c) A, D, C, B. (d) 1000, 1110, 1010, 0000. (e) F2' = 1100, F4' = 0100. (f) 16, 12, 15, 12: média 13,75 (era 12,5), melhor 16 (igual).",
res="passo = 7,5/15 = 0,5.\n(a)\n| Ind. | bits | pos. | x | f = x(8−x) |\n| A | 1010 | 10 | 5,0 | 5·3 = 15 |\n| B | 0010 | 2 | 1,0 | 1·7 = 7 |\n| C | 1000 | 8 | 4,0 | 4·4 = 16 |\n| D | 1100 | 12 | 6,0 | 6·2 = 12 |\nΣ = 50; média 12,5; melhor 16 (C, que já é o ótimo x = 4).\n(b)\n| Ind. | f | p | acum. |\n| A | 15 | 0,30 | 0,30 |\n| B | 7 | 0,14 | 0,44 |\n| C | 16 | 0,32 | 0,76 |\n| D | 12 | 0,24 | 1,00 |\n(c) 0,25 → A; 0,81 → D; 0,70 → C; 0,40 → B. Casais: A×D e C×B.\n(d) A = 10|10, D = 11|00 → F1 = 10+00 = 1000; F2 = 11+10 = 1110.\nC = 10|00, B = 00|10 → F3 = 10+10 = 1010; F4 = 00+00 = 0000.\n(e) F2 = 1110, bit 3: 1→0 → 1100. F4 = 0000, bit 2: 0→1 → 0100.\n(f)\n| Filho | bits | pos. | x | f |\n| F1 | 1000 | 8 | 4,0 | 16 |\n| F2' | 1100 | 12 | 6,0 | 12 |\n| F3 | 1010 | 10 | 5,0 | 15 |\n| F4' | 0100 | 4 | 2,0 | 2·6 = 12 |\nΣ = 55; média 55/4 = 13,75 (subiu de 12,5); melhor 16 (manteve).\nSem a mutação, F4 = 0000 (x = 0, f = 0) e F2 = 1110 (x = 7, f = 7): média 9,5. A mutação, aqui, ajudou.")

add(id="ga-16",tipo="aberta",dif="dificil",
enun="GERAÇÃO COMPLETA 2 (mochila + roleta + elitismo). Mochila de 16 kg, itens do AG02, aptidão pela regra do 0 (peso > 16 ⇒ aptidão 0).\n"+ROL+"\nSorteios, nesta ordem: r = 0,50; 0,20; 0,85; 0,60 (casal 1 = 1º e 2º selecionados; casal 2 = 3º e 4º).\nCruzamento após o gene 3 (filho 1 = início do 1º pai + final do 2º; filho 2 = o contrário; o casal 2 gera os filhos 3 e 4).\nMutação: gene 2 do filho 1 e gene 1 do filho 4.\nElitismo e = 1: o melhor da geração 0 entra no lugar do pior filho.\n(a) Avalie a população. (b) Tabela da roleta. (c) Selecionados. (d) Filhos e aptidões. (e) Mutação. (f) Nova população, média e melhor.",
fig="Item:   1   2   3   4   5   6   7\nPeso:   3   2   1   6   4   5   7\nValor: 10   7   4  13   8  12  17\n\nN1 = 1010101\nN2 = 0010011\nN3 = 0110001\nN4 = 1001011",
resp="(a) N1 39; N2 33; N3 28; N4 0 (21 kg). (b) Σ=100; p = 0,39/0,33/0,28/0; acum. 0,39/0,72/1,00/1,00. (c) N2, N1, N3, N2. (d) F1 0010101 (29), F2 1010011 (43), F3 0110011 (40), F4 0010001 (21). (e) F1' 0110101 (36), F4' 1010001 (31). (f) 36, 43, 40, N1 = 39 (no lugar de F4'): média 39,5 (era 25), melhor 43 (era 39).",
res="(a)\n| Ind. | itens | peso | valor | apt. |\n| N1 1010101 | 1,3,5,7 | 3+1+4+7 = 15 | 10+4+8+17 = 39 | 39 |\n| N2 0010011 | 3,6,7 | 1+5+7 = 13 | 4+12+17 = 33 | 33 |\n| N3 0110001 | 2,3,7 | 2+1+7 = 10 | 7+4+17 = 28 | 28 |\n| N4 1001011 | 1,4,6,7 | 3+6+5+7 = 21 | 10+13+12+17 = 52 | 0 |\nΣ = 100; média 25; melhor 39.\n(b)\n| Ind. | apt. | p | acum. |\n| N1 | 39 | 0,39 | 0,39 |\n| N2 | 33 | 0,33 | 0,72 |\n| N3 | 28 | 0,28 | 1,00 |\n| N4 | 0 | 0 | 1,00 (fatia vazia) |\n(c) 0,50 → N2; 0,20 → N1; 0,85 → N3; 0,60 → N2. Casais: N2×N1 e N3×N2. N4 nunca pode sair.\n(d) N2 = 001|0011, N1 = 101|0101:\nF1 = 001+0101 = 0010101: itens 3,5,7; 1+4+7 = 12 kg; 4+8+17 = 29.\nF2 = 101+0011 = 1010011: itens 1,3,6,7; 3+1+5+7 = 16 kg; 10+4+12+17 = 43.\nN3 = 011|0001, N2 = 001|0011:\nF3 = 011+0011 = 0110011: itens 2,3,6,7; 2+1+5+7 = 15 kg; 7+4+12+17 = 40.\nF4 = 001+0001 = 0010001: itens 3,7; 1+7 = 8 kg; 4+17 = 21.\n(e) F1' = 0110101: itens 2,3,5,7; 2+1+4+7 = 14 kg; 7+4+8+17 = 36.\nF4' = 1010001: itens 1,3,7; 3+1+7 = 11 kg; 10+4+17 = 31.\n(f) Filhos: 36, 43, 40, 31. O pior é F4' (31); N1 (39) entra no lugar dele.\nNova população: F1' 36, F2 43, F3 40, N1 39 → Σ = 158, média 39,5 (era 25); melhor 43 (era 39).\nF2 = 1010011 (43) é o ótimo desta mochila (conferido testando os 128 cromossomos).")

add(id="ga-17",tipo="aberta",dif="dificil",
enun="Mochila de 16 kg (itens do AG02), representação por permutação + decodificador: percorre a ordem da esquerda para a direita e coloca o item se o peso acumulado continuar ≤ 16 kg; se não couber, PULA e segue até o fim.\nP1 = 6 2 7 1 4 3 5   P2 = 3 5 1 7 6 2 4\n(a) Decodifique P1 e P2 (itens, peso, valor).\n(b) Por que o cruzamento de um ponto após a posição 3 não serve? Mostre.\n(c) OX: copie as posições 3 a 5 de P1 nas mesmas posições; complete as vagas, da esquerda para a direita, com os itens que faltam na ordem em que aparecem em P2. Escreva e decodifique o filho.\n(d) Mutação por troca: troque as posições 2 e 6 do filho OX e decodifique.",
fig="Item:   1   2   3   4   5   6   7\nPeso:   3   2   1   6   4   5   7\nValor: 10   7   4  13   8  12  17",
resp="(a) P1: itens 2,3,6,7, 15 kg, valor 40. P2: itens 1,3,5,7, 15 kg, valor 39. (b) 6 2 7 7 6 2 4 repete 7, 6, 2 e perde 1, 3, 5. (c) 3 5 7 1 4 6 2 → itens 1,3,5,7, 15 kg, 39. (d) 3 6 7 1 4 5 2 → itens 1,3,6,7, 16 kg, 43.",
res="(a) P1: põe 6 (5), 2 (7), 7 (14); pula 1 (17); pula 4 (20); põe 3 (15); pula 5 (19). Itens 2,3,6,7; 15 kg; 7+4+12+17 = 40.\nP2: põe 3 (1), 5 (5), 1 (8), 7 (15); pula 6 (20), 2 (17), 4 (21). Itens 1,3,5,7; 15 kg; 10+4+8+17 = 39.\n(b) 6 2 7 | 7 6 2 4: itens 7, 6, 2 aparecem duas vezes e 1, 3, 5 somem: não é uma permutação.\n(c) Trecho de P1 nas posições 3–5: 7 1 4. Faltam, na ordem de P2: 3, 5, 6, 2. Filho: 3 5 7 1 4 6 2.\nDecodifica: põe 3 (1), 5 (5), 7 (12), 1 (15); pula 4 (21), 6 (20), 2 (17). Itens 1,3,5,7; 15 kg; 39.\n(d) Troca posições 2 (5) e 6 (6): 3 6 7 1 4 5 2.\nDecodifica: põe 3 (1), 6 (6), 7 (13), 1 (16); pula 4 (22), 5 (20), 2 (18). Itens 1,3,6,7; 16 kg; 10+4+12+17 = 43 (o ótimo).\nNa permutação, mutação 'inverter bit' não existe: troca-se um par de posições.")

json.dump(Q,open("/home/ringas/faculdade/UNESP-BCC/IA/P1/estudo_P1/05_ag_questoes.json","w",encoding="utf-8"),ensure_ascii=False,indent=2)
print(len(Q))
