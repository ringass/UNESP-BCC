# Resumo da P1 de Inteligência Artificial

**Prova:** quarta, 02/12, horário da aula · 2 h · individual, sem consulta, a caneta · 6 páginas (3 folhas), gerada por IA.

## Como a prova funciona (orientações do Prof. Clayton)

- Respostas curtas: um número, uma tabela preenchida, uma marcação ou uma justificativa de uma linha.
- **Não tem código** para escrever nem para ler. As contas são feitas à mão.
- **Mostre as contas.** A correção considera o caminho, e um erro no começo não é descontado de novo nos itens que dependem dele.
- As **convenções** de cada simulação (ordem dos filhos, quando testar o objetivo, como desempatar) vêm escritas no enunciado. Leia antes de começar e siga exatamente o que estiver lá, mesmo que seja diferente do que está aqui.
- Leia cada questão até o fim antes de responder. Travou? Pule e volte depois.

| Tema | O que você precisa saber fazer | Valor |
|---|---|---|
| Agentes inteligentes | PEAS; classificar o ambiente com justificativa; simular agente reativo e calcular desempenho; tipos de agente; racionalidade ≠ onisciência | 2,0 |
| Busca cega | Simular largura, profundidade e custo uniforme: ordem de saída da fronteira, objetivo encontrado, custo | 2,0 |
| A* e heurísticas | h1 (fora do lugar) e h2 (Manhattan) no 8-puzzle; gerar estados; f = g + h; A* vs gulosa; admissibilidade e dominância | 2,0 |
| Busca adversarial | Valores Minimax, jogada escolhida, poda alfa-beta e por que o ramo é cortado | 2,0 |
| Algoritmos genéticos | Uma geração à mão: decodificar, aptidão, roleta e sorteio, cruzamento e mutação | 2,0 |

### Por ser uma prova gerada por IA, espere

- Enunciados longos e explícitos, com as convenções declaradas e itens (a), (b), (c) encadeados.
- Tabelas para preencher (fronteira por iteração, h por peça, roleta com acumulada, α/β por nó).
- Exemplos muito parecidos com os exemplos resolvidos dos artigos da disciplina.
- Perguntas de "justifique em uma linha": tenha frases prontas para admissibilidade, poda alfa-beta, racionalidade e cada propriedade de ambiente.


---

## Roteiro de estudo

| Etapa | O quê | Tempo |
|---|---|---|
| Bloco 1 · Agentes inteligentes | PEAS, classificar ambiente, tipos de agente, simular o aspirador. | 50 min |
| Pausa | Água, levanta, 10 minutos. | 10 min |
| Bloco 2 · Busca cega | Largura, profundidade e custo uniforme à mão numa árvore. | 60 min |
| Bloco 3 · A* e heurísticas | h1, h2 no 8-peças, gerar filhos, f = g + h, admissível e dominância. | 70 min |
| Pausa maior | Come alguma coisa. | 15 min |
| Bloco 4 · Minimax e alfa-beta | Subir valores, escolher a jogada, podar e justificar. | 50 min |
| Bloco 5 · Algoritmos genéticos | Decodificar, aptidão, roleta, cruzamento, mutação. | 60 min |
| Pausa | 10 minutos. | 10 min |
| Simulado (aba Simulado) | Faça no papel sem olhar; o que errar, volte ao bloco. | 30 min |
| Amanhã antes da prova | Só o checklist abaixo, as 6 linhas e as pegadinhas das fichas rápidas. Nada de matéria nova. E durma! | 20 min |

## Na hora da prova

- [ ] Ler a questão inteira, principalmente as convenções: ordem dos filhos, quando testa o objetivo, desempate, objetivo do 8-peças, ordem dos movimentos da vazia, quem é MAX.
- [ ] Mostrar as contas. A correção considera o caminho, e um erro no começo não é descontado de novo nos itens seguintes.
- [ ] Busca: tabela retirado | fronteira. A*: sempre g + h = f. Minimax: escrever α e β em cada nó.
- [ ] Agentes: cada propriedade com uma linha de justificativa. PEAS com critérios verificáveis.
- [ ] AG: escrever os pesos dos bits embaixo do cromossomo; faixas da roleta antes dos sorteios.
- [ ] Travou? Pula e volta. 2 horas sobram para 5 questões curtas.

## A matéria toda em 6 linhas

1. Agente = sensores → programa → atuadores. Racional = melhor desempenho esperado (não onisciente).
2. Busca = retira, testa, expande, insere. Fila (largura), pilha (profundidade), menor g (custo uniforme).
3. A* = menor g + h. h admissível (≤ real) → ótimo. h2 (Manhattan) domina h1 (fora do lugar).
4. Minimax: MAX pega o maior, MIN pega o menor, valores sobem. Poda quando α ≥ β.
5. AG: decodifica → aptidão → roleta (faixas acumuladas) → corta e troca → inverte bit.
6. Leia as convenções. Mostre as contas. Durma.

---

# 01 - Agentes inteligentes (vale 2,0 na P1)

> Fonte: artigo "Agentes inteligentes: descrever o problema antes de escolher o algoritmo" + slides da aula 02 (Rossi). Use os termos e a convenção abaixo, que são os da aula.

## Ficha rápida (comece por aqui)

> **A ideia em uma frase.** Agente é qualquer coisa que percebe o ambiente por sensores e age sobre ele por atuadores. Antes de escolher algoritmo, você descreve a tarefa (PEAS) e o tipo de ambiente; isso diz quão "esperto" o agente precisa ser.

**Racionalidade não é onisciência.** O agente racional escolhe a ação que maximiza o desempenho **esperado**, dado o que percebeu até agora e o que já sabe. Isso depende de 4 coisas: medida de desempenho, conhecimento prévio, ações disponíveis e sequência de percepções. Onisciência seria saber o resultado **real** de cada ação antes de agir, o que é impossível, então não se cobra.

- Robô olha o corredor, não vê ninguém, atravessa, e uma maca sai de uma porta fora da câmera: **foi racional** (fez o melhor com o que dava para saber).
- Robô atravessa sem olhar e nada acontece: **não foi racional**. Olhar era barato, e acertar por sorte não conta. Coletar informação faz parte da racionalidade.

**PEAS: as 4 perguntas**

| Letra | Pergunta | Dica |
|---|---|---|
| P · desempenho | Como sei que foi bem? | Critérios verificáveis: tempo, acertos, colisões, custo. Nunca "fazer bem o trabalho". |
| E · ambiente | Onde atua e com quem convive? | Não esqueça pessoas e outros agentes. |
| A · atuadores | Como ele muda o mundo? | Isso sai do agente? Alto-falante é atuador. |
| S · sensores | Como ele recebe informação? | Isso entra no agente? Microfone é sensor. |

**Propriedades do ambiente (a pergunta que decide cada uma)**

| Propriedade | Pergunta |
|---|---|
| Completamente × parcialmente observável | Os sensores mostram tudo o que importa para decidir, a cada instante? |
| Determinístico × não determinístico (estratégico) | Estado atual + minha ação definem o próximo estado? Se a única incerteza vem da jogada de outro agente: **estratégico** (convenção da aula). |
| Episódico × sequencial | A decisão de agora afeta as decisões futuras? Se não: episódico. |
| Estático × dinâmico (semidinâmico) | O mundo fica parado enquanto o agente pensa? Se para, mas o desempenho piora com o tempo (relógio do xadrez): **semidinâmico**. |
| Discreto × contínuo | Número limitado e bem definido de estados, percepções e ações? |
| Agente único × multiagente | Tem outros agentes? Cooperativo (ganham juntos) ou competitivo (o ganho de um é a perda do outro)? |

**Classificações para saber de cor (Tabela 2 do artigo)**

| Ambiente | Obs. | Det. | Epis. | Estát. | Disc. | Agentes |
|---|---|---|---|---|---|---|
| Palavras cruzadas | Compl. | Det. | Seq. | Estát. | Discr. | Único |
| Aspirador (aula) | Parcial | Det. | Seq. | Estát. | Discr. | Único |
| Jogo da velha | Compl. | Estratégico | Seq. | Estát. | Discr. | Multi (compet.) |
| Triagem de radiografias | Compl. | Det. | Episód. | Estát. | Cont. | Único |
| Xadrez com relógio | Compl. | Estratégico | Seq. | Semidin. | Discr. | Multi (compet.) |
| Táxi autônomo | Parcial | Não det. | Seq. | Dinâm. | Cont. | Multi (coop. e compet.) |

**Tipos de agente (cada um adiciona uma capacidade)**

| Tipo | Como decide | Use quando… |
|---|---|---|
| Reativo simples | Regras "se condição, então ação" sobre a percepção atual. | A percepção atual basta (ambiente completamente observável). Ex.: termostato. |
| Baseado em modelo | Guarda estado interno (o que não vê agora), usando "como o mundo evolui" e "o que minhas ações fazem". | Ambiente parcialmente observável; precisa lembrar. |
| Baseado em objetivos | Projeta o futuro: "se eu fizer a, chego ao objetivo?". Usa busca/planejamento. | Precisa de uma sequência de ações para chegar lá. |
| Baseado em utilidade | Função U(estado) → número real; escolhe a maior utilidade (esperada). | Várias formas de atingir o objetivo, critérios conflitantes, incerteza. |
| Com aprendizagem | Qualquer um dos 4 acima + melhora com a experiência. | Ambiente desconhecido ou que muda. |

Componentes do agente com aprendizagem: **elemento de desempenho** (escolhe as ações), **crítico** (compara com um padrão e dá feedback), **elemento de aprendizado** (faz as melhorias), **gerador de problemas** (sugere experimentos novos, mesmo que pareçam piores agora).

Na prova, a resposta é sempre "o tipo **mínimo** que dá conta, e por quê", ligando uma propriedade do ambiente a uma capacidade do agente.

**Exemplo resolvido: PEAS de um GPS de carro**

- **P:** tempo de viagem; chegar ao destino certo; instruções dadas a tempo de o motorista agir; poucas rotas erradas.
- **E:** ruas e estradas, trânsito, outros carros, obras e acidentes, o motorista.
- **A:** tela (mostra a rota), alto-falante (instruções por voz).
- **S:** receptor GPS (posição), dados de trânsito pela internet, tela de toque/microfone (destino), relógio.
- **Classificação:** parcialmente observável (não vê acidente que ninguém reportou); não determinístico (o motorista pode não seguir, o trânsito muda); sequencial (entrar numa rua muda as opções seguintes); dinâmico (o trânsito anda enquanto ele calcula); contínuo (posição e tempo; se o enunciado modelar as ruas como grafo, vira discreto, e vale escrever essa ressalva); multiagente (outros motoristas).
- **Tipo:** baseado em utilidade. Várias rotas chegam ao destino, e ele pondera tempo × distância × chance de congestionamento.

**Aspirador: convenção do artigo.** Quadrados A e B; ações Direita, Esquerda, Aspirar, NoOp. Reativo: se sujo, aspira; se em A, Direita; se em B, Esquerda. Os quadrados limpos são contados **no fim de cada passo, depois da ação**. M1 = soma dos limpos; M2 = M1 − nº de movimentos. No exemplo do artigo (os dois sujos, robô em A, 10 passos): reativo M1 = 18, 8 movimentos, M2 = 10; com memória (NoOp quando sabe que está tudo limpo) M1 = 18, 1 movimento, M2 = 17. A medida de desempenho define o que é racional.

**Pegadinhas da ficha**

- Jogo da velha não é "não determinístico" por não saber a jogada do adversário: é **estratégico**. Gamão (dados) é que é não determinístico.
- Episódico ≠ estático. Esteira de inspeção: episódica (uma peça não afeta a outra) e dinâmica (a esteira não espera).
- Xadrez com relógio = semidinâmico. Sem relógio = estático.
- "Usa um mapa", "planeja a rota" não vão no PEAS: isso é o tipo de agente.
- Medida de desempenho (do projetista, no PEAS) ≠ função utilidade (interna do agente).
- Termostato é reativo simples, não "baseado em objetivos": ele não simula o futuro, só compara a leitura com limites.
- Aprendizagem não é o 5º degrau: é outra dimensão. Até um reativo simples pode aprender.

---

## 1. O que o professor cobra

1. Descrever um agente pelo **PEAS**.
2. **Classificar o ambiente** (observável, determinístico/estratégico, episódico, estático, discreto, nº de agentes) **e justificar**.
3. **Simular um agente reativo** passo a passo e **calcular uma medida de desempenho**.
4. **Reconhecer o tipo de agente** a partir de uma descrição.
5. Explicar por que **racionalidade não é onisciência**.

Formato esperado: tabela preenchida, marcação, número ou justificativa de uma linha. A prova deve se parecer com os exemplos resolvidos do artigo (aspirador de 2 quadrados, Rô, semáforo, termostato, xadrez com relógio).

---

## 2. Conceitos-chave (definições curtas)

| Termo | Definição da aula |
|---|---|
| **Agente** | Tudo que percebe o ambiente por **sensores** e age sobre ele por **atuadores**. |
| **Percepção** | Informação dos sensores sobre o ambiente **naquele instante**. |
| **Sequência de percepções** | **Histórico completo** de tudo que o agente já percebeu. |
| **Função do agente** | Descrição matemática/abstrata: mapeia **sequência de percepções -> ação** (f : P* -> A). |
| **Programa do agente** | Implementação **concreta** da função, rodando numa arquitetura. |
| **Agente = arquitetura + programa** | Arquitetura = computador com sensores e atuadores. O trabalho da IA é projetar o programa. |
| **Medida de desempenho** | Avalia a **sequência de estados do ambiente** (não o esforço do agente). Está no PEAS. |
| **Agente racional** | Para cada sequência de percepções, escolhe a ação que **maximiza a medida de desempenho esperada**, dada a evidência das percepções e o conhecimento interno. |
| **Onisciência** | Saber o resultado real de cada ação. **Impossível.** Maximizaria o desempenho **real**. |
| **Aprendizado** | O agente amplia o conhecimento inicial com a experiência. |
| **Autonomia** | Comportamento determinado pela **própria experiência**, não só pelo conhecimento embutido. |

### Racionalidade depende de 4 coisas
1. medida de desempenho; 2. conhecimento prévio do ambiente; 3. ações possíveis; 4. sequência de percepções até agora.

### Racionalidade x onisciência (frase para decorar)
- **Racionalidade** maximiza o desempenho **esperado** (com o que o agente percebeu e sabe).
- **Onisciência** maximizaria o desempenho **real**. Não se cobra do agente o que ele não podia saber.
- Resultado ruim **não** prova irracionalidade. Resultado bom por sorte (atravessar sem olhar) **não** prova racionalidade.
- **Coletar informação** (olhar antes de atravessar) faz parte da racionalidade.

### Por que não usar a tabela como programa
No aspirador há 2 x 2 = **4 percepções** possíveis. Linhas da tabela até o horizonte T:

`linhas(T) = 4^1 + 4^2 + ... + 4^T`

| T | 1 | 2 | 3 | 10 |
|---|---|---|---|---|
| linhas | 4 | 20 | 84 | 1.398.100 |

Conclusão: a tabela descreve bem a **função**, mas é péssimo **programa**. A IA busca programas pequenos.

---

## 3. PEAS

| Letra | Significado | Pergunta |
|---|---|---|
| **P** | Performance (medida de desempenho) | Como saberemos que foi bem? |
| **E** | Environment (ambiente) | Onde atua e com o que/quem convive? |
| **A** | Actuators (atuadores) | Por quais meios **modifica** o ambiente? |
| **S** | Sensors (sensores) | Por quais meios **recebe** informação? |

PEAS do táxi autônomo (exemplo da aula):
- **P:** viagem segura, rápida, sem violar leis de trânsito, confortável, maximizar lucro.
- **E:** ruas, estradas, outros veículos, pedestres, clientes.
- **A:** direção, acelerador, freio, embreagem, seta, buzina.
- **S:** câmera, sonar, velocímetro, GPS, sensores do motor.

### Os 4 tropeços do PEAS (o artigo avisa)
1. **P vago** ("fazer bem o trabalho"). Escreva critérios verificáveis: tempo, acertos, colisões, custo.
2. **Trocar sensor por atuador.** Teste: "isso **entra** ou **sai** do agente?" (alto-falante = atuador; microfone = sensor).
3. **Esquecer os outros agentes no E** (pessoas, veículos, outros robôs). Isso muda a classificação.
4. **Colocar o programa no PEAS** ("usa mapa", "planeja rota"). Isso é tipo de agente, não ambiente de tarefa.

### Medir o ambiente, não o agente
A medida avalia **estados do ambiente** ("chão limpo"), não "quantidade de sujeira aspirada" (o agente poderia despejar e aspirar de novo).

---

## 4. Propriedades do ambiente (convenção da aula)

| Propriedade | Pergunta-teste | Se SIM | Se NÃO | Exemplo |
|---|---|---|---|---|
| **Observável** | Os sensores dão, a cada instante, **tudo que é relevante** para decidir? | Completamente observável | Parcialmente observável | Sudoku: completo. Aspirador (só vê o próprio quadrado): parcial. |
| **Determinístico** | Próximo estado = f(estado atual, ação do agente) **apenas**? | Determinístico | Não determinístico (há acaso) | Palavras cruzadas: det. Gamão (dados): não det. |
| **Estratégico** | É determinístico **exceto** pelas ações de outros agentes? | Estratégico | (ver acima) | Jogo da velha, damas, xadrez. |
| **Episódico** | A decisão de agora **afeta** decisões futuras? | **Não afeta**: episódico | **Afeta**: sequencial | Triagem de radiografias: episódico. Xadrez, Rô: sequencial. |
| **Estático** | O mundo **muda enquanto o agente pensa**? | **Não muda**: estático | Muda: dinâmico | Palavras cruzadas: estático. Táxi: dinâmico. |
| **Discreto** | Número **limitado e bem definido** de percepções/ações/estados? | Discreto | Contínuo | Jogo da velha: discreto. Táxi (posição, velocidade): contínuo. |
| **Nº de agentes** | Há **outros agentes** no ambiente? | Multiagente (cooperativo ou competitivo) | Agente único | Palavras cruzadas: único. Jogo da velha: multi competitivo. |

Atenção ao par episódico/sequencial: **episódico = decisões independentes**.

Casos especiais:
- **Semidinâmico** (do livro, não dos slides): o mundo não muda enquanto o agente pensa, **mas o desempenho piora** (xadrez com relógio). Pergunta em duas partes: o mundo muda enquanto pensa? Se não, o desempenho piora?
- **Conhecido x desconhecido** (complemento do livro): o agente conhece as "leis" do ambiente? Não confundir com observável.
- Multiagente: **cooperativo** (todos ganham juntos) ou **competitivo** (ganho de um é perda do outro).

### Tabela de referência do artigo (decorar o padrão)

| Ambiente | Obs. | Det. | Epis. | Est. | Disc. | Agentes |
|---|---|---|---|---|---|---|
| Palavras cruzadas | Compl. | Det. | Seq. | Estático | Discreto | Único |
| Mundo do aspirador (da aula) | Parcial | Det. | Seq. | Estático | Discreto | Único |
| Jogo da velha | Compl. | Estratégico | Seq. | Estático | Discreto | Multi (competitivo) |
| Triagem de radiografias | Compl. | Det. | **Episódico** | Estático | **Contínuo** | Único |
| Táxi autônomo | Parcial | Não det. | Seq. | Dinâmico | Contínuo | Multi (coop. e compet.) |
| Robô Rô (hospital) | Parcial | Não det. | Seq. | Dinâmico | Contínuo | Multi (coop.) |

O mundo real costuma ser o "pior caso": parcialmente observável, não determinístico, sequencial, dinâmico, contínuo, multiagente.

---

## 5. Tipos de agente

Quatro tipos básicos, em ordem crescente de sofisticação. **Aprendizagem** é outra dimensão, que se acrescenta a qualquer um.

| Tipo | Ideia | Pergunta que responde | Limite / quando usar |
|---|---|---|---|
| **Reativo simples** | Regras **condição-ação** sobre a **percepção atual**; ignora o histórico. | "Que ação devo executar agora?" | Só funciona se a percepção atual basta (ambiente completamente observável). Pode entrar em **laço infinito**. Ex.: termostato. |
| **Reativo baseado em modelo** | Mantém **estado interno** (modelo do mundo) que depende do histórico. Precisa saber **como o mundo evolui** e **o que minhas ações fazem**. | "Como está o mundo agora?" | Ambientes **parcialmente observáveis**. Ainda decide por regras. |
| **Baseado em objetivos** | Modelo + **objetivos** (situações desejáveis). Pergunta "o que acontece se eu fizer a?". Usa **busca e planejamento**. | "Como ele ficará se eu fizer a?" | Atingir situação por **sequência de ações**. Objetivo é **binário** (atinge ou não). Mudar o objetivo não exige reescrever regras. |
| **Baseado em utilidade** | **U : estado -> R**: número que mede "sucesso/felicidade". Escolhe a **maior utilidade esperada**. | "Quão bom será esse estado?" | Várias formas de atingir o objetivo, **critérios conflitantes**, **incerteza**. Pondera probabilidade pela importância. |
| **Com aprendizagem** | 4 componentes (abaixo). | | Ambiente **desconhecido** ou que muda. |

### Componentes do agente com aprendizagem
| Componente | Papel |
|---|---|
| **Elemento de desempenho** | Seleciona as ações externas (é "o agente completo" dos tipos anteriores). |
| **Crítico** | Avalia o desempenho **em relação a um padrão fixo** e dá realimentação. |
| **Elemento de aprendizado** | Faz os **aperfeiçoamentos** no elemento de desempenho. |
| **Gerador de problemas** | Sugere ações que levam a **experiências novas e informativas** (mesmo piores a curto prazo). |

### Como escolher o tipo (resposta de prova = "tipo mínimo + por quê")
| Se a tarefa exige... | Tipo mínimo |
|---|---|
| A percepção atual basta | Reativo simples |
| Lembrar o que não se vê agora | Baseado em modelo |
| Chegar a uma situação por sequência de ações | Baseado em objetivos |
| Escolher entre alternativas que atingem o objetivo / equilibrar critérios / incerteza | Baseado em utilidade |
| Ambiente desconhecido ou que muda | Qualquer um, com aprendizagem |

Os tipos são **cumulativos**: cada um contém o anterior e acrescenta uma capacidade.

**Medida de desempenho x função utilidade:** a medida é critério do projetista/observador (está no PEAS; todo agente tem). A utilidade é peça **interna** (só o agente baseado em utilidade tem).

---

## 6. Passo a passo por tipo de questão

### A) PEAS
1. P: 3 a 5 critérios **verificáveis** (tempo, colisões, acertos, custo, conforto).
2. E: lugar + coisas + **pessoas/outros agentes**.
3. A: o que o agente **faz** (sai dele).
4. S: o que o agente **lê** (entra nele).
5. Conferir os 4 tropeços da seção 3.

### B) Classificar ambiente
Para cada propriedade escreva **classificação + justificativa de uma linha**, usando a pergunta-teste:
- Observável: "o sensor vê tudo que importa?" Cite o que **não** vê.
- Determinístico: "o mesmo estado + mesma ação dá sempre o mesmo resultado?" Se a única incerteza é o outro agente: **estratégico**.
- Episódico: "esta decisão muda as próximas?"
- Estático: "o mundo muda enquanto penso?"
- Discreto: "posso contar as percepções/ações?"
- Agentes: quem mais age? Coopera ou compete?

### C) Simular agente reativo e calcular desempenho
1. Anote **posição inicial** e **sujeira inicial**; leia a **convenção** da medida (quando contar, quanto vale).
2. A cada passo t: (i) a percepção é o estado **antes** da ação; (ii) aplique a regra; (iii) atualize o mundo; (iv) conte (se a convenção diz "ao final do passo", conte **depois** da ação).
3. Some os pontos. Se houver penalidade por movimento, conte **só Direita/Esquerda** (Aspirar e NoOp não são movimentos).
4. Escreva a conta no papel (ex.: 1 + 1 + 2 + ... = 10).

### D) Tipo de agente a partir de descrição
Procure a palavra-chave: só olha a leitura atual -> reativo simples; lembra/estima o que não vê -> modelo; planeja sequência até um destino -> objetivos; compara alternativas com número/probabilidade -> utilidade; melhora com a experiência -> aprendizagem. Justifique por que o tipo mais simples **não basta**.

---

## 7. Exemplo resolvido 1: simulação no mundo do aspirador

**Enunciado.** Dois quadrados A e B. Robô começa em **A**; **A e B sujos**. Ações: Direita, Esquerda, Aspirar, NoOp. Percepção: [local, Limpo/Sujo]. Agente **reativo simples**: se sujo, Aspirar; senão, se em A, Direita; se em B, Esquerda. Medida **M1**: +1 por quadrado limpo contado **ao final de cada passo (depois da ação)**. **M2** = M1 menos 1 ponto por movimento. Simule 6 passos.

| t | Percepção | Ação | Estado depois (A, B) | Limpos ao final |
|---|---|---|---|---|
| 1 | [A, Sujo] | Aspirar | A limpo, B sujo | 1 |
| 2 | [A, Limpo] | Direita | robô em B; B sujo | 1 |
| 3 | [B, Sujo] | Aspirar | A limpo, B limpo | 2 |
| 4 | [B, Limpo] | Esquerda | robô em A | 2 |
| 5 | [A, Limpo] | Direita | robô em B | 2 |
| 6 | [B, Limpo] | Esquerda | robô em A | 2 |

- **M1** = 1 + 1 + 2 + 2 + 2 + 2 = **10**.
- Movimentos (t = 2, 4, 5, 6) = **4**.
- **M2** = 10 - 4 = **6**.

Se fosse um agente **com memória** (baseado em modelo), que fica em NoOp ao saber que os dois estão limpos: t4 NoOp, t5 NoOp, t6 NoOp. M1 = 10 (igual), movimentos = 1, M2 = **9**. Sob M1 os dois empatam (ambos racionais); sob M2 o vaivém do reativo vira irracional. **O mesmo comportamento pode ser racional ou não conforme a medida de desempenho.**

(No artigo, a versão de 10 passos dá M1 = 18 para os dois, M2 = 10 para o reativo e 17 para o com memória. Confira se você refaz esses números.)

---

## 8. Exemplo resolvido 2: PEAS + classificação (termostato inteligente de sala)

Termostato liga o aquecedor se T < 20 °C e desliga se T > 22 °C.

- **P:** temperatura entre 20 e 22 °C o máximo do tempo; baixo consumo de energia; poucas ligações/desligamentos.
- **E:** sala, aquecedor, moradores, portas e janelas, clima externo.
- **A:** relé que liga/desliga o aquecedor, display.
- **S:** sensor de temperatura, relógio.

| Propriedade | Classificação | Justificativa (1 linha) |
|---|---|---|
| Observável | Parcialmente | Mede a temperatura num ponto, não a da sala toda nem a previsão do tempo. |
| Determinístico | Não determinístico | Janela aberta, sol e pessoas alteram o resultado de "ligar". |
| Episódico | Sequencial | Ligar agora muda a temperatura das próximas leituras. |
| Estático | Dinâmico | A temperatura muda enquanto o agente decide. |
| Discreto | Contínuo | A temperatura e o tempo variam continuamente. |
| Agentes | Multiagente (ou único) | Moradores mexem em janelas e no aparelho; se o enunciado disser que não há ninguém, agente único. |

**Tipo de agente:** **reativo simples**: decide só pela leitura atual com regras condição-ação (T<20: ligar; T>22: desligar; entre 20 e 22: NoOp). Não tem estado interno (quem "lembra" se está ligado é o próprio aquecedor), não projeta futuro, não calcula utilidade.

---

## 9. Exemplo resolvido 3: utilidade esperada (Rô, duas rotas)

Central: 4 min (prob. 0,7) ou 12 min (prob. 0,3). Serviço: sempre 7 min.

| Caso | Utilidade | Central | Serviço | Escolha |
|---|---|---|---|---|
| Rotina | U(t) = -t | 0,7(-4) + 0,3(-12) = -6,4 | -7,0 | **Central** (-6,4 > -7,0) |
| Urgente | U = 1 se t <= 8, senão 0 | 0,7(1) + 0,3(0) = 0,7 | 1,0 | **Serviço** |

Mesmas rotas e probabilidades, decisões opostas: por isso o agente precisa de **utilidade** (um objetivo binário não distingue as rotas).

---

## 10. Pegadinhas e erros comuns

- **Jogo da velha é estratégico**, não "não determinístico". Gamão (dados) é não determinístico.
- **Observável não é "ver tudo"**: é ter o que é **relevante** para a decisão (triagem de radiografia: completamente observável).
- **Episódico x estático** são perguntas diferentes. Esteira de inspeção: episódica **e** dinâmica.
- Episódico **não** é "uma só decisão": é decisões que **não se afetam**.
- **Xadrez com relógio**: tabuleiro não muda enquanto pensa, mas o desempenho piora = semidinâmico. Sem relógio = estático. Não é dinâmico.
- **Medida de desempenho** (do projetista, no PEAS) x **função utilidade** (interna do agente).
- **"Com aprendizagem" não é o 5º degrau**: é outra dimensão (um reativo simples pode aprender; um de utilidade pode não aprender).
- Reativo simples **só olha a percepção atual**; mais regras não criam informação que o sensor não dá (aspirador sem sensor de posição precisa de **modelo**).
- Resultado ruim não significa irracional; acertar por sorte não significa racional.
- Na simulação: percepção = estado **antes** da ação; conte a medida **depois** da ação (convenção do enunciado).
- Movimento = Direita/Esquerda. Aspirar e NoOp não são.
- Atuador x sensor: **sai** x **entra**.
- Se o enunciado não deixar claro (ex.: contínuo x discreto), **escreva a ressalva** de uma linha. A justificativa vale tanto quanto a classificação.

---

## 11. Autoteste (leitura ativa)

**1. Qual a diferença entre função do agente e programa do agente?**
<details><summary>Resposta</summary>Função: descrição abstrata, sequência de percepções -> ação. Programa: implementação concreta dessa função numa arquitetura.</details>

**2. Um robô olha os dois lados, atravessa a rua e é atingido por algo que caiu do céu. Foi irracional?**
<details><summary>Resposta</summary>Não. Racionalidade maximiza o desempenho esperado com o que se percebe e sabe; o evento era imprevisível. Exigir o contrário seria exigir onisciência.</details>

**3. Quantas linhas tem a tabela do aspirador para T = 3?**
<details><summary>Resposta</summary>4 + 16 + 64 = 84.</details>

**4. Escreva o que é o P do PEAS de um robô de limpeza, com 3 critérios verificáveis.**
<details><summary>Resposta</summary>Ex.: quantidade de quadrados limpos ao final; consumo de bateria; número de colisões; tempo para limpar.</details>

**5. Alto-falante e microfone: qual é sensor e qual é atuador?**
<details><summary>Resposta</summary>Alto-falante: atuador (sai). Microfone: sensor (entra).</details>

**6. Por que o jogo da velha é estratégico e não não determinístico?**
<details><summary>Resposta</summary>Dado o tabuleiro e a jogada, o próximo tabuleiro é único; a única incerteza é a escolha do adversário.</details>

**7. Como classificar uma linha de inspeção onde cada peça é avaliada isoladamente?**
<details><summary>Resposta</summary>Episódica (avaliar uma peça não muda a próxima) e dinâmica (a esteira não espera).</details>

**8. Xadrez com relógio: estático, dinâmico ou semidinâmico?**
<details><summary>Resposta</summary>Semidinâmico: o tabuleiro não muda enquanto pensa, mas o tempo corre e o desempenho piora.</details>

**9. Qual tipo de agente lida melhor com ambiente parcialmente observável? O que ele guarda?**
<details><summary>Resposta</summary>Reativo baseado em modelo. Guarda um estado interno (modelo do mundo), atualizado com como o mundo evolui e o que as ações fazem.</details>

**10. Por que um agente baseado em objetivos não escolhe entre duas rotas que atingem o destino?**
<details><summary>Resposta</summary>O objetivo é binário: as duas satisfazem. É preciso uma função utilidade (grau) para desempatar.</details>

**11. Cite os 4 componentes do agente com aprendizagem e o papel de cada um.**
<details><summary>Resposta</summary>Elemento de desempenho (age), crítico (avalia vs. padrão fixo), elemento de aprendizado (faz os aperfeiçoamentos), gerador de problemas (sugere experiências novas).</details>

**12. No aspirador: [A,Limpo] seguido de Direita é o que num agente reativo simples? E o que o faz entrar em laço infinito?**
<details><summary>Resposta</summary>Uma regra condição-ação. Sem sensor de localização, [Limpo] é idêntico em A e B, e qualquer regra fixa o deixa preso batendo na parede.</details>

**13. Calcule a utilidade esperada: ação com 60% de chance de U = 10 e 40% de U = 0.**
<details><summary>Resposta</summary>0,6 x 10 + 0,4 x 0 = 6.</details>

**14. Autonomia é o mesmo que ausência de conhecimento inicial?**
<details><summary>Resposta</summary>Não. Autonomia é comportamento determinado pela experiência do agente; raramente se exige autonomia completa desde o início.</details>


---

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

## Ficha rápida (comece por aqui)

> **A ideia em uma frase.** Todas as buscas fazem o mesmo laço: **retira** um nó da fronteira → **testa** se é objetivo → **expande** (gera filhos) → **insere** os filhos na fronteira. A única diferença entre os algoritmos é qual nó sai da fronteira.

| Algoritmo | Fronteira | Quem sai primeiro |
|---|---|---|
| Largura | Fila (FIFO) | O mais antigo → nível por nível |
| Profundidade | Pilha (LIFO) | O mais novo → desce um ramo até o fim |
| Custo uniforme | Fila de prioridade por g(n) | O de menor custo acumulado g |

**Receita para a prova**

1. Leia as convenções do enunciado: ordem dos filhos (normalmente esquerda → direita), quando testa o objetivo (normalmente na retirada) e desempate (normalmente: quem entrou antes sai antes).
2. Faça uma tabela com 2 colunas: **nó retirado | fronteira depois da expansão**.
3. Largura: filhos vão para o fim da fila. Profundidade: filhos vão para o topo da pilha, de forma que o filho da esquerda fique em cima (sai primeiro). Custo uniforme: escreva cada nó com seu g (ex.: B1, A2) e reordene.
4. Pare quando **retirar** um objetivo (não quando ele aparece!). Responda: ordem de saída, qual objetivo, custo.

**Exemplo resolvido: custo uniforme no mapa de rotas (do artigo).** Estradas: S–A 5, S–B 2, B–C 3, C–G 2, A–G 5. Ir de S a G.

| Retirado | Fronteira ordenada por g |
|---|---|
| S0 | [B2, A5] |
| B2 | [A5, C5] |
| A5 | [C5, G10] ← G apareceu, mas **não** para |
| C5 | [G7] ← o caminho por C chega a G com 7 < 10, atualiza |
| G7 | objetivo retirado: S → B → C → G, custo 7 |

Se testasse o objetivo na geração, pararia com custo 10 (errado). Por isso o teste é na retirada.

**Propriedades (para perguntas teóricas)**

| Algoritmo | Completa? | Ótima? | Tempo | Espaço |
|---|---|---|---|---|
| Largura | sim (b finito) | sim, se custos iguais | O(b^d) | O(b^d), guarda tudo |
| Custo uniforme | sim (custos ≥ ε > 0) | sim | O(b^(1+⌊C*/ε⌋)) | O(b^(1+⌊C*/ε⌋)) |
| Profundidade | não | não | O(b^m) | O(b·m), só o caminho |
| Prof. limitada | só se l ≥ d | não | O(b^l) | O(b·l) |
| Prof. iterativa | sim | sim, se custos iguais | O(b^d) | O(b·d) |

b = máximo de filhos; d = profundidade da solução mais rasa; m = profundidade máxima. "Custo uniforme" não quer dizer custos iguais: quer dizer que expande por g.

**A árvore-chave: três algoritmos, três respostas** (é o Exercício P3 do banco de questões)

```
                    S
          2/        |1        \4
         A          B           C
       3/ \1      1/ \6         |1
       D   H      E   F        G2*
      2|          |2
      G1*        G3*
```

- Largura: S, A, B, C, D, H, E, F, G2 → acha **G2** (o mais raso), custo 5.
- Profundidade: S, A, D, G1 → acha **G1** (primeiro do ramo da esquerda), custo 7.
- Custo uniforme: S0, B1, A2, E2, H3, C4, G3(4) → acha **G3** (o mais barato), custo 4.

**Pegadinhas da ficha**

- Parar quando o objetivo é gerado. Só para quando ele é retirado (a não ser que o enunciado diga o contrário: leia!).
- Na profundidade, empilhar os filhos na ordem errada. O filho da esquerda tem que sair primeiro.
- Profundidade iterativa é ótima só com custos iguais (acha o mais raso, não o mais barato).
- Esquecer o empate. Escreva a regra no canto da folha antes de começar.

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


---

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

## Ficha rápida (comece por aqui)

> **A ideia em uma frase.** A* é o custo uniforme com uma "bússola": soma o que já gastou (g) com uma estimativa do que falta (h) e expande o menor **f = g + h**.

**custo uniforme: f = g · gulosa: f = h · A\*: f = g + h**

**As duas heurísticas do 8-peças.** Objetivo usado na atividade e no artigo: `1 2 3 / 8 _ 4 / 7 6 5` (confira no enunciado; os slides do Prof. André usam `1 2 3 / 4 5 6 / 7 8 _`).

- **h1 = peças fora do lugar.** Conta quantas peças não estão na casa do objetivo. A vazia não conta.
- **h2 = distância de Manhattan.** Para cada peça: |Δlinha| + |Δcoluna| até sua casa no objetivo. Soma tudo. A vazia não conta.

**Gerar os filhos.** Quem se move é a vazia, na ordem do enunciado (artigo: E, D, S, I; atividade: Cima, Baixo, Esquerda, Direita). Vazia no canto → 2 filhos; na borda → 3; no centro → 4. O filho que volta ao estado do pai é repetido e é descartado.

**Exemplo resolvido (do artigo)**

```
estado        objetivo
1 3 _         1 2 3
8 2 5         8 _ 4
7 4 6         7 6 5
```

h1: no lugar estão 1, 8, 7. Fora: 3, 2, 5, 4, 6 → **h1 = 5**.

| Peça | Está (lin,col) | Deveria | Dist. | Peça | Está | Deveria | Dist. |
|---|---|---|---|---|---|---|---|
| 1 | (0,0) | (0,0) | 0 | 5 | (1,2) | (2,2) | 1 |
| 2 | (1,1) | (0,1) | 1 | 6 | (2,2) | (2,1) | 1 |
| 3 | (0,1) | (0,2) | 1 | 7 | (2,0) | (2,0) | 0 |
| 4 | (2,1) | (1,2) | 2 | 8 | (1,0) | (1,0) | 0 |

**h2** = 0+1+1+2+1+1+0+0 = **6**. A solução ótima tem 6 movimentos: h2 acertou em cheio, h1 ficou abaixo. As duas são ≤ custo real, como deve ser (o A* expande 6 nós com h2 e 8 com h1).

**Receita do traçado do A\* à mão**

1. Tabela: passo | retirado (g + h = f) | filhos gerados (g + h = f) | Abertos depois.
2. Retire de Abertos o menor f. Empate: quem entrou antes (ou a regra do enunciado).
3. Se for objetivo, pare (teste na retirada). Senão, gere os filhos na ordem do enunciado, descarte repetidos, calcule g (= pai + 1), h e f.
4. Escreva sempre as três parcelas g + h = f. Mesmo errando a soma, o raciocínio conta ponto.

**Admissível, consistente, dominância**

| Conceito | Definição | Para que serve |
|---|---|---|
| Admissível | h(n) ≤ h*(n) sempre (nunca superestima; é otimista) | A* em árvore é ótimo |
| Consistente | h(n) ≤ c(n, n′) + h(n′) em toda aresta (desigualdade triangular) | A* em grafo é ótimo. Toda consistente é admissível (o contrário nem sempre). |
| Dominância | h2(n) ≥ h1(n) em todo n, as duas admissíveis | h2 é mais informada → A* expande menos nós |

**Frases prontas de uma linha**

- *h1 é admissível:* toda peça fora do lugar precisa se mover pelo menos 1 vez.
- *h2 é admissível:* cada movimento move 1 peça 1 casa, então reduz a soma de Manhattan em no máximo 1.
- *h2 domina h1:* uma peça fora do lugar está a pelo menos 1 casa de distância, então h2 ≥ h1 sempre.
- *Problema relaxado:* tirar regras do jogo gera heurísticas admissíveis. "Peça atravessa outras" → Manhattan (h2). "Peça teleporta" → peças fora do lugar (h1).
- *A\* × gulosa:* a gulosa (f = h) é rápida, mas míope. No mapa de rotas ela vai S → A → G com custo 10, enquanto o A* acha S → B → C → G com custo 7. A gulosa não é completa nem ótima.

**Pegadinhas da ficha**

- Contar a vazia em h1/h2. Nunca.
- Manhattan: somar linhas + colunas. Peça no canto oposto = 2 + 2 = 4, não 2.
- Ordenar Abertos por h (isso é gulosa) ou por g (custo uniforme). A* é pela soma.
- h depende só do estado, não do caminho. O mesmo tabuleiro tem sempre o mesmo h.
- "A* é sempre ótimo": só com h admissível (árvore) / consistente (grafo).
- Misturar "mover a peça" com "mover a vazia" no meio do exercício.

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


---

# 04 — Busca adversarial: Minimax e poda alfa-beta (vale 2,0)

> Fontes: `artigo_minimax.pdf` (Prof. Clayton, principal), `aula_busca_adversarial.pdf`, lista resolvida
> (Murilo), `adversarial.py` / `Minimax_Lab.ipynb`. Todas as árvores deste arquivo foram conferidas
> por script (minimax + alfa-beta registrando as folhas não visitadas).

## Ficha rápida (comece por aqui)

> **A ideia em uma frase.** Com adversário, a melhor jogada é a que garante o melhor resultado mesmo que o adversário jogue perfeitamente. MAX (nós) pega o **maior** valor dos filhos; MIN (adversário) pega o **menor**. Os valores nascem nas folhas e sobem.

Um jogo tem 6 componentes: S0 (estado inicial), To-Move(s) (de quem é a vez), Actions(s) (jogadas legais), Result(s, a) (estado depois da jogada), Is-Terminal(s) (acabou?), Utility(s, p) (valor do final: +1, 0, −1). A utilidade só existe nos estados finais.

**Receita do Minimax**

1. Marque os níveis: raiz = MAX, depois MIN, depois MAX… (▲ = MAX, ▼ = MIN).
2. Das folhas para cima: nó MIN recebe o menor dos filhos, nó MAX o maior.
3. Decisão: na raiz, MAX escolhe o filho cujo valor é igual ao valor da raiz.

**O clássico do livro** (`x` = folha podada pela alfa-beta)

```
                 ▲ A = 3
        a1/       a2|       \a3
     ▼ B=3        ▼ C≤2       ▼ D=2
    / | \        / | \       / | \
   3 12  8      2  x  x    14  5  2
                   4  6
```

B = min(3, 12, 8) = 3. C = min(2, 4, 6) = 2. D = min(14, 5, 2) = 2. A = max(3, 2, 2) = 3 → jogada **a1**. MAX garante pelo menos 3. Ir para D "por causa do 14" é erro: quem escolhe em D é MIN, e ele pega o 2.

**Poda alfa-beta**

- **α** = o melhor que MAX já tem garantido no caminho. Começa em −∞, só sobe, é atualizado nos nós MAX.
- **β** = o melhor que MIN já tem garantido. Começa em +∞, só desce, é atualizado nos nós MIN.
- α e β **descem** do pai para o filho; os **valores sobem** do filho para o pai.
- **Poda quando α ≥ β**: os filhos que faltam naquele nó não são examinados.

> **Justificativa pronta para a prova** (adapte os números): "Em C, depois da folha 2, β = 2: MIN garante que C vale no máximo 2. Mas MAX já tem α = 3 garantido em B. Como α = 3 ≥ β = 2, MAX nunca escolheria C, então as folhas 4 e 6 não podem mudar a decisão e são podadas."

No exemplo do livro: depois de B, α = 3 na raiz. Em C, a primeira folha dá β = 2 ≤ 3 → poda 4 e 6. Em D: 14 (β = 14), 5 (β = 5), 2 (β = 2): só na última fica abaixo de α, e não sobra nada para podar. Resultado igual: 3, jogada a1, olhando 7 das 9 folhas.

A poda não é aproximação: dá exatamente o mesmo valor do Minimax. Quanto ela economiza depende da ordem dos filhos (melhor jogada primeiro: de O(b^m) para cerca de O(b^(m/2))). Minimax: tempo O(b^m), espaço O(b·m) (é uma busca em profundidade).

**Pegadinhas da ficha**

- Escolher o ramo da maior folha. Quem decide nos nós MIN é o adversário.
- Usar média nos nós MIN. Média é para jogos com sorte (dados), não com adversário.
- Atualizar α em nó MIN ou β em nó MAX. α ↔ MAX, β ↔ MIN.
- Achar que a poda sempre corta "as duas últimas folhas". Depende dos valores e da ordem.
- MAX não é "sempre o X": é o jogador que estamos ajudando.

---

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


---

# 05 — Algoritmos genéticos / Computação evolutiva (vale 2,0)

> Fontes: `artigo_computacao_evolutiva_v2.pdf` (Prof. Clayton, revisto em 23/11, **principal**),
> `aula_computacao_evolutiva.pdf` (slides), `Algoritmo_Genético_Lab.html` (laboratório da função
> f(x1..x4)), `Lab_AG.pdf` (AG passo a passo da formação de grupos), `aula.pdf` (notas manuscritas),
> Exercício AG02 (mochila da Defesa Civil) e a resolução do Murilo. Todas as contas deste arquivo
> foram conferidas por script.

## Ficha rápida (comece por aqui)

> **A ideia em uma frase.** Imitar a evolução: uma população de soluções candidatas (cromossomos) é avaliada pela aptidão; as melhores têm mais chance de virar pais; os pais cruzam e os filhos sofrem mutação. Repete por várias gerações.

**população → aptidão → seleção → cruzamento (p_c) → mutação (p_m) → nova geração**

Os três ingredientes: variação (mutação), hereditariedade (cruzamento), seleção. Vocabulário: cromossomo = codificação da solução; gene = cada posição; genótipo = os bits; fenótipo = a solução real que eles descrevem.

**Passo 1 · Decodificar o cromossomo binário**

- Inteiro: cada bit vale uma potência de 2, **da direita para a esquerda** (1, 2, 4, 8, 16…). `01101 = 0·16 + 1·8 + 1·4 + 0·2 + 1·1 = 13`.
- Real num intervalo [mín, máx] com b bits ("a régua" dos slides do Prof. Clayton):

  **x = mín + posição × (máx − mín) / (2^b − 1)**

  Ex.: 110 com 3 bits em [1, 10]: posição = 6; passo = 9/7 ≈ 1,29; x = 1 + 6 × 1,29 ≈ 8,71. Divide por 2^b − 1 (8 marcas, 7 espaços), não por 2^b. E não esqueça de somar o mín.
- "Leva ou não leva" (mochila): gene i = 1 → item i vai. Some peso e valor só dos itens com 1 e confira se a quantidade de itens bate com a quantidade de 1s.

**Passo 2 · Aptidão.** Aplique a função do enunciado no valor decodificado (ex.: f(x) = x²). Na mochila: soma dos valores, e se passar do limite, aptidão 0 (ou multa: f = valor − λ·excesso). A aptidão é do indivíduo inteiro, não de um item.

**Passo 3 · Roleta**

1. Some as aptidões: Σf.
2. Probabilidade de cada um: p_i = f_i / Σf.
3. Faixas acumuladas: o 1º vai de 0 até p₁, o 2º de p₁ até p₁+p₂, e assim por diante até 1.
4. Para cada número sorteado r, veja em que faixa ele cai: esse é o escolhido. (No lab, o escolhido é o primeiro cuja acumulada é ≥ r; siga a regra do enunciado na fronteira das faixas.)

A roleta exige aptidão ≥ 0 e é sensível à escala (um "super-indivíduo" domina). A alternativa é o torneio: sorteia k indivíduos e o melhor vence (k grande = mais pressão seletiva, converge rápido e perde diversidade).

**Passo 4 · Cruzamento de um ponto.** Corta os dois pais na mesma posição e troca as caudas. Com probabilidade 1 − p_c não cruza (filhos = cópias dos pais).

```
0110|1  ×  1100|0   →   0110 0   e   1100 1
```

**Passo 5 · Mutação.** Cada gene do filho é invertido (0 ↔ 1) com probabilidade p_m (regra prática p_m ≈ 1/L, L = nº de genes). Sem mutação a população vira clones e trava (convergência prematura); com mutação demais vira busca aleatória.

**Elitismo:** os e melhores passam intactos para a próxima geração, então a melhor solução nunca se perde.

**Exemplo do artigo (mochila com torneio), para ler uma vez.** 8 itens, limite 20 kg, aptidão = valor (0 se passar do limite). A = 11000100 (18 kg, 23), B = 00111010 (18 kg, 25), C = 10101000 (23 kg → 0), D = 01010101 (17 kg, 24). Torneios k = 2 escolhem A, B, D, B. Cruzamento após o gene 4 gera 11001010 (25 kg → 0), 00110100 (21), 01011010 (26), 00110101 (23). Mutação no gene 2 de 00110100 → 01110100 (15 kg, 29). O melhor sobe de 25 para 29.

**Pegadinhas da ficha**

- Ler o binário ao contrário: o bit mais à direita vale 1.
- Régua: dividir por 2^b em vez de 2^b − 1; esquecer o mín.
- Roleta: errar a faixa acumulada. Escreva as faixas antes de olhar os sorteios.
- Mochila: esquecer um bit 1 na soma (confira: nº de itens = nº de 1s).
- Multa com sinal trocado: em aptidão é valor − λ·excesso; em custo, −valor + λ·excesso.
- Sem mutação → clones → trava. Mutação demais → busca aleatória.

---

## 0. O que cai (palavras do professor)

> "Executar uma geração à mão: **decodificar** o cromossomo binário, calcular a **aptidão**, montar a
> **roleta** e **sortear**, fazer **cruzamento** e **mutação**."

Formato: tabela preenchida, número, marcação ou justificativa de uma linha. Sem código. As
convenções (como o número sorteado cai na roleta, onde é o corte, quais bits mutam) **vêm escritas
no enunciado**: leia antes de calcular. Mostre as parcelas: erro no começo não é descontado de novo
nos itens seguintes.

Roteiro típico: *f(x) = ..., x com N bits em [a, b], 4 indivíduos* → (a) decodificar → (b) aptidão →
(c) tabela da roleta → (d) quem sai com r = ... → (e) cruzamento após o bit k → (f) mutação nos bits
indicados → (g) nova população, média e melhor.

---

## 1. Ideia e vocabulário

Imitar a evolução com **soluções candidatas** no lugar de organismos. Três ingredientes:
**variação** (indivíduos diferentes), **hereditariedade** (filhos parecem com os pais) e
**seleção** (os mais aptos deixam mais descendentes). Proposto por John Holland (anos 1970).
Sem garantia de ótimo; otimiza **exatamente** o que a aptidão mede (inclusive os defeitos dela).

| Termo | Significado na aula |
|---|---|
| **Cromossomo** (indivíduo) | A codificação de uma solução: a fila de bits. |
| **Gene** | Uma posição do cromossomo (aqui, um bit). |
| **Alelo** | O valor que o gene assume (0 ou 1). |
| **Genótipo** | O que está escrito: os bits. Cruzamento e mutação mexem **aqui**. |
| **Fenótipo** | O que aparece no problema: os números reais x, ou a carga da van. |
| **Decodificação** | Tradução genótipo → fenótipo ("a régua"). |
| **Aptidão** (fitness) | A nota do indivíduo, calculada a partir do fenótipo. A seleção olha **só a nota**. |
| **População** | Conjunto de N cromossomos de uma geração (tamanho fixo). |
| **Geração** | Uma volta do laço: avaliar → elite → selecionar → cruzar → mutar → nova população. |
| **Espaço de busca** | Todos os cromossomos possíveis: 2^L, com L = número de bits. |
| **Pressão seletiva** | O quanto a seleção favorece os melhores (k do torneio, por exemplo). |

> Analogia dos slides: "Na natureza, a seca julgou o bico, não o DNA. No AG, a seleção julga a nota,
> não os bits."

## 2. O algoritmo em uma página (artigo, Seção 4)

1. Gere uma população inicial de N indivíduos (aleatórios).
2. Avalie a aptidão de cada um.
3. Repita até o critério de parada:
   - (a) copie os **e** melhores para a próxima geração (**elitismo**);
   - (b) **selecione** pais, favorecendo os mais aptos (torneio ou roleta);
   - (c) **cruze** os pais com probabilidade p_c (senão, filhos = cópias dos pais);
   - (d) aplique **mutação** aos filhos, gene a gene, com probabilidade p_m;
   - (e) avalie os filhos; elite + filhos formam a nova população.
4. Devolva o melhor indivíduo encontrado.

Todo o conhecimento do problema está em **duas decisões**: a representação e a função de aptidão.

## 3. Codificação binária e decodificação (a régua)

Cada variável real ganha um **bloco de b bits**. Os bits dizem a **posição** (um inteiro de 0 a
2^b − 1); o intervalo [mín, máx] diz o **valor**:

```
              máx − mín
x = mín + posição · ─────────        (b = nº de bits da variável)
               2^b − 1
```

Receita (3 passos):
1. **Bits → posição**: binário → decimal, bit mais significativo à **esquerda**
   (pesos 2^(b−1), ..., 4, 2, 1).
2. **Tamanho do passo**: (máx − mín) / (2^b − 1). Com b bits há 2^b marcas e **2^b − 1 espaços**.
3. **Ande a partir do mínimo**: x = mín + posição · passo.

Exemplo dos slides (b = 3; x2 ∈ [1, 10]; fila 110):
posição = 4 + 2 + 0 = 6; passo = 9/7 ≈ 1,29; x2 = 1 + 6 · 9/7 ≈ **8,71**.
A mesma fila 110 vale 1,71 em x1 ∈ [0, 2], 5,39 em x3 ∈ [0; 6,28] e 0,29 em x4 ∈ [−1; 0,5].
"Os bits dizem a marca; a régua diz o valor."

Conferências rápidas: **000...0 = mín** e **111...1 = máx** (sempre!).

Erros comuns (slides):
- **Esquecer o mín**: a fila 000 daria x2 = 0 (e ln 0 não existe). Certo: x2 = 1.
- **Dividir por 2^b**: a última marca nunca chega ao máx (111 daria 1 + 7·9/8 = 8,875, não 10).
- Ler o binário de trás para frente.

Várias variáveis: o cromossomo é a concatenação dos blocos (4 variáveis × 3 bits = 12 genes);
decodifique bloco a bloco, cada um com **sua** régua. Precisão × tamanho: mais bits = passo menor,
mas o espaço dobra a cada bit (com b = 10, passo 9/1023 ≈ 0,0088, mas 2^40 cromossomos).

Representação binária "direta" (mochila/van): gene i = 1 se o item i vai. Aqui não há régua: o
fenótipo é a lista de itens. Outras representações citadas: reais, **permutações** (ordens) e
árvores (programas).

## 4. Função de aptidão e restrições

- Função contínua: aptidão = f(x) do fenótipo (ex.: lab: f(x) = x1² + ln(x2) + sin(x3)/(1 − x4)).
- **Mochila / van (regra do 0)**: se o peso ≤ capacidade, aptidão = soma dos valores; senão, **0**.
  `f(x) = Σ v_i x_i (+ bônus de sinergia b_k x_ik x_jk)` se Σ w_i x_i ≤ W, senão 0.
- Esquecer a restrição → o AG leva **tudo** (todos os genes = 1). "O algoritmo acertou; a função
  estava errada." (ConcepTest 3)

**Defeitos da regra do 0**: joga fora quanto a carga estoura (1 kg acima = 40 kg acima) e, se a
maioria for inválida, a seleção vira sorteio. Alternativas: **penalidade gradual** e **reparo**
(tirar itens até caber).

**Penalidade proporcional** (artigo, Seção 12):

```
f(x)     =  valor(x) − λ · excesso(x)        (maximizar)
custo(x) = −valor(x) + λ · excesso(x)        (minimizar)      excesso = max(0, peso − W)
```

- Numa carga válida, custo = −valor: **maximizar valor ≡ minimizar custo**.
- **Calibrar λ**: para cada inválido, exija custo **maior** que o do melhor válido:
  `−valor_inv + λ · excesso > −valor_melhor_válido` → λ > ganho/excesso. Menor λ **inteiro**
  respeitando o **>** estrito (se der λ > 4, a resposta é 5; com 4 há empate).
- Quem dita a multa é o inválido que **viola por pouco e ganha muito** (maior ganho por kg).
- **Limite seguro**: λ = soma dos valores de todos os itens (pesos inteiros ⇒ excesso ≥ 1).
- **Sinal errado** (−valor − λ·excesso) **premia** o excesso. Teste: aumente o excesso; tem de piorar.
- Com multa, a aptidão pode ficar **negativa**: o torneio não se incomoda; a **roleta exige
  aptidões não negativas**.

Auditoria antes de calcular (artigo): (1) numere os genes sob os bits; (2) nº de itens = nº de 1s;
(3) some pesos com parcelas, compare com o limite, calcule o excesso; (4) some valores; (5) só então
aptidão/custo.

Notas manuscritas / Lab_AG (formação de grupos): a mesma ideia aparece como **custo = soma de
multas ponderadas**: custo = w_E·D + w_S·S + w_P·P + w_R·R (pesos do script 1, 10, 1, 3), "quanto
menor, melhor". D = desequilíbrio Σ_h T·(max_k m(k,h) − min_k m(k,h)); S = grupos sem Python forte;
P = pedidos não atendidos; R = Σ max(0, r_k − 1) não respondentes juntos.

## 5. Seleção

### 5.1 Roleta (proporcional à aptidão)

```
p_i = f_i / Σ_j f_j          acumulada_i = p_1 + ... + p_i      (a última vale 1)
```

Receita da tabela:

| Ind. | f_i | p_i = f_i/Σf | acumulada |
|---|---|---|---|
| ... | ... | ... | ... |
| Σ | Σf | 1,00 | — |

Sorteio: cada indivíduo ocupa o intervalo **(acum. anterior, acum. própria]**. Para cada r,
escolha o **primeiro** indivíduo cuja acumulada é **≥ r** (é o que o laboratório faz:
`if (r <= acumulada) return i`). Alguns enunciados usam [anterior, própria) — só faz diferença se r
cair **exatamente** numa fronteira; siga o enunciado. Variante: girar sobre a soma (r ∈ [0, Σf))
e comparar com as aptidões acumuladas, sem dividir.

- Aptidão 0 ⇒ fatia vazia ⇒ **nunca** é escolhido.
- Número esperado de cópias de i em N sorteios = N · p_i.
- **Sensível à escala**: aptidões próximas (23, 25, 24) dão chances quase iguais; um
  "super-indivíduo" (1000 contra 25) leva > 90% dos sorteios e mata a diversidade.
- **Aptidão negativa**: some uma constante. No lab: "Aptidão usada na roleta = f(x) + 2" (neste
  domínio f ≥ −2; somar 2 garante fatias positivas).

### 5.2 Torneio (o padrão do artigo e do código)

Sorteie k indivíduos; o de **maior aptidão** (ou menor custo) vira pai. Repita para a mãe.
- Só compara **quem é melhor**, não por quanto: imune à escala e a aptidões negativas.
- k = **pressão seletiva**: k grande → converge rápido e perde diversidade (k = 10: 87,9%);
  k pequeno → explora mais (k = 2: 97,8%; k = 3: 96,2%). "Mais pressão não é mais qualidade: é mais
  pressa." Com k = N vence sempre o melhor.

### 5.3 Ranking (só no laboratório)

Ordena por aptidão; a probabilidade depende da **posição**, não do valor:
p = posição / (N(N+1)/2), com o pior na posição 1 e o melhor na posição N.

## 6. Cruzamento (hereditariedade)

**Um ponto**: corte após o gene k; filho 1 = início do pai 1 + fim do pai 2; filho 2 = o contrário.

```
pai 1: 1 1 0 | 0 1 0 1        corte após o gene 3
pai 2: 0 0 1 | 1 1 1 0
filho1: 1 1 0 | 1 1 1 0
filho2: 0 0 1 | 0 1 0 1
```

- Com probabilidade 1 − p_c **não** cruza: filhos = cópias (p_c típico 0,6–0,9; usado 0,9).
- Nenhum bit é inventado, só remisturado; pais iguais → filhos iguais aos pais.
- Pais válidos podem gerar filho **inválido** (estoura o peso).
- Variantes citadas: **dois pontos** e **uniforme** (cada gene sorteado de um dos pais).
- Blocos construtivos (Holland): o cruzamento junta "pedaços bons" de pais diferentes.
- **Permutação**: um ponto gera repetidos/faltantes → usa-se **OX**: copie o trecho de P1 nas
  mesmas posições; complete as vagas, **da esquerda para a direita**, com os que faltam, **na ordem
  em que aparecem em P2**.

## 7. Mutação (variação)

Cada gene do filho é invertido (0 ↔ 1) **independentemente**, com probabilidade p_m.
- Regra prática: **p_m = 1/L** (≈ 1 bit por filho). Número esperado de bits mutados = L · p_m.
- Sem mutação (p_m = 0): clones por volta da geração 33, preso em 80% do ótimo
  (**convergência prematura**). Demais (p_m = 0,2): busca aleatória (77,5%). 1/60 → 97,8%.
- A maioria das mutações piora; ela serve para **manter a diversidade** e criar o que nenhum pai
  tinha (ConcepTest 2: resposta C). Consertar filho acima do peso é **reparo**, não mutação.
- Permutação: inverter não existe → **mutação por troca** de duas posições.
- Na prova, os bits a mutar vêm dados ("inverta o bit 3 do filho 2"). Conte da **esquerda**, a
  partir de 1.

## 8. Elitismo, parâmetros e diversidade

- **Elitismo (e)**: os e melhores passam **intactos** → o melhor da população **nunca piora**
  (a média pode piorar). Usado e = 2. Exemplo do artigo: com e = 1, o melhor da geração anterior
  **substitui o filho inválido/pior**. e ≈ N: a população não se renova; e = N: nada muda.
- Tamanho N: maior → mais diversidade e mais custo (N = 10 c/ 3000 ger.: 91,3% × N = 100 c/ 300: 97,8%).
- Critério de parada: nº de gerações, tempo, estagnação ("sem melhora há X gerações").
- **Exploração × explotação**: seleção forte, elitismo, pouca mutação **explotam**; mutação,
  torneio pequeno, população grande **exploram**.
- **Termômetro** (melhor × média): média colada no melhor = clones = convergência prematura
  (ajuste: mais mutação, k menor); média muito abaixo = muitas inválidas (rever penalidade).
- Avaliações: N + G·(N − E). AG é estocástico: relate média/mín/máx de várias execuções.
- Quando usar: aptidão **caixa-preta** (simulação). Mochila simples: gulosa/PD exata ganham.
  No Free Lunch: nenhum algoritmo é melhor em todos os problemas.

## 9. Exemplo completo: uma geração à mão (estilo prova)

**Enunciado.** Maximizar f(x) = x², x ∈ [−5, 10], 4 bits, x = −5 + posição·(10 − (−5))/(2⁴ − 1) =
−5 + posição·1. População: A = 1100, B = 1010, C = 0000, D = 0110. Roleta: escolhe o primeiro
indivíduo com acumulada ≥ r; r = 0,20; 0,60; 0,81; 0,45 (pares: 1º×2º, 3º×4º). Corte após o bit 2.
Mutação: bit 4 do filho 2 e bit 4 do filho 4.

**(a)(b) Decodificar e avaliar** (passo = 15/15 = 1):

| Ind. | bits | posição | x | f = x² |
|---|---|---|---|---|
| A | 1100 | 8+4 = 12 | −5+12 = 7 | 49 |
| B | 1010 | 8+2 = 10 | 5 | 25 |
| C | 0000 | 0 | −5 | 25 |
| D | 0110 | 4+2 = 6 | 1 | 1 |
| | | | Σ | **100** |

(C = 0000 vale x = −5, não 0: **não esqueça o mín**. Média 25, melhor 49.)

**(c) Roleta:**

| Ind. | f | p | acumulada | intervalo |
|---|---|---|---|---|
| A | 49 | 0,49 | 0,49 | (0; 0,49] |
| B | 25 | 0,25 | 0,74 | (0,49; 0,74] |
| C | 25 | 0,25 | 0,99 | (0,74; 0,99] |
| D | 1 | 0,01 | 1,00 | (0,99; 1] |

**(d) Sorteio:** 0,20 → A; 0,60 → B; 0,81 → C; 0,45 → A. Pares: **A×B** e **C×A**
(A saiu duas vezes; D nenhuma: é a seleção agindo).

**(e) Cruzamento após o bit 2:**

| Par | pais | filhos |
|---|---|---|
| A×B | 11\|00 e 10\|10 | F1 = 11\|10 = 1110; F2 = 10\|00 = 1000 |
| C×A | 00\|00 e 11\|00 | F3 = 00\|00 = 0000; F4 = 11\|00 = 1100 |

**(f) Mutação:** F2 = 1000 → bit 4 → **1001**; F4 = 1100 → bit 4 → **1101**.

**(g) Nova população:**

| Filho | bits | posição | x | f |
|---|---|---|---|---|
| F1 | 1110 | 14 | 9 | 81 |
| F2' | 1001 | 9 | 4 | 16 |
| F3 | 0000 | 0 | −5 | 25 |
| F4' | 1101 | 13 | 8 | 64 |
| | | | Σ = 186 | média **46,5** |

Média 25 → 46,5; melhor 49 → **81**. O ótimo é 1111 (x = 10, f = 100): F1 está a um bit dele.

## 10. Pegadinhas

1. Denominador **2^b − 1** (espaços), não 2^b (marcas). Confira: 111...1 tem de dar o máx.
2. Bit mais significativo à **esquerda**: 1100 = 12, não 3.
3. Começar no **mín** (fila 000...0 = mín, não 0). Intervalo negativo: mín = −5 ⇒ x = −5 + ...
4. Várias variáveis: separe os blocos e use a régua de **cada** variável.
5. Roleta: a coluna **acumulada** termina em 1,00; aptidão 0 = fatia vazia; use a regra do
   intervalo do enunciado (r exatamente na fronteira!).
6. Aptidão negativa: some a constante dada **antes** de dividir (o torneio dispensa isso).
7. Ordem dos filhos: filho 1 = **início do pai 1** + fim do pai 2. "Corte após o bit k" = os k
   primeiros bits ficam.
8. Mutação: inverta **só** os bits indicados, contando a partir de 1 pela esquerda; depois
   **decodifique e reavalie** o filho.
9. Mochila: conte os 1s = nº de itens; peso **igual** à capacidade é **válido** (≤).
10. λ: inequação **estrita**; λ > 4 ⇒ 5. Quem dita é o inválido de maior ganho por kg.
11. Elitismo garante que o **melhor** não piora; a **média** pode piorar.
12. Média da população inclui os inválidos (aptidão 0).

## 11. Autoteste

1. x ∈ [0, 3], 4 bits. Decodifique 1010.
<details><summary>Resposta</summary>posição 10; passo 3/15 = 0,2; x = 0 + 10·0,2 = <b>2,0</b>.</details>

2. Quantos cromossomos existem com 3 variáveis de 5 bits?
<details><summary>Resposta</summary>L = 15 bits ⇒ 2^15 = <b>32 768</b>.</details>

3. Aptidões 10, 20, 30, 40. Acumuladas da roleta? Quem sai com r = 0,35 (primeiro com acum. ≥ r)?
<details><summary>Resposta</summary>p = 0,1; 0,2; 0,3; 0,4 ⇒ acum. 0,1; 0,3; 0,6; 1,0. r = 0,35 ⇒ <b>3º indivíduo</b>.</details>

4. Pais 111000 e 010101, corte após o bit 2. Filhos?
<details><summary>Resposta</summary>11|0101 = <b>110101</b> e 01|1000 = <b>011000</b>.</details>

5. L = 20 bits, p_m = 1/L. Quantos bits mutam em média por filho?
<details><summary>Resposta</summary><b>1</b> (L·p_m).</details>

6. Por que a roleta não aceita f = −3?
<details><summary>Resposta</summary>Fatia negativa não existe (probabilidade &lt; 0). Some uma constante (lab: f + 2) ou use torneio.</details>

7. Inválido com valor 50 e excesso 2; melhor válido vale 44. Menor λ inteiro?
<details><summary>Resposta</summary>−50 + 2λ &gt; −44 ⇒ λ &gt; 3 ⇒ <b>λ = 4</b> (com 3 empata).</details>

8. Com elitismo, o melhor da população pode piorar de uma geração para outra? E a média?
<details><summary>Resposta</summary>Melhor: <b>não</b> (a elite passa intacta). Média: <b>pode</b> (filhos ruins).</details>

9. Média da população colada na melhor aptidão depois de poucas gerações indica o quê?
<details><summary>Resposta</summary>Convergência prematura (clones). Ajuste: mais mutação ou torneio com k menor.</details>

10. Genótipo ou fenótipo: "x = 8,71"? "110"? "itens 1, 3 e 7"?
<details><summary>Resposta</summary>8,71 = fenótipo; 110 = genótipo; itens 1, 3, 7 = fenótipo (o genótipo seria 1010001).</details>
