# 01 - Agentes inteligentes (vale 2,0 na P1)

> Fonte: artigo "Agentes inteligentes: descrever o problema antes de escolher o algoritmo" + slides da aula 02 (Rossi). Use os termos e a convenção abaixo, que são os da aula.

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
