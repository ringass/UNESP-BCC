# Contexto para continuar (handoff · 01/12/2026)

Material de estudo da **P1 de Inteligência Artificial** (prova: qua 02/12, 2 h, sem consulta, 5 temas × 2,0, prova gerada por IA, 6 páginas). Fontes originais em `../conteudos da P1/` (as orientações do professor estão em `orientacoes_prof_prova.txt`).

## O que já existe

| Arquivo | O que é |
|---|---|
| `RESUMO_P1.md` | Resumo único para leitura ativa: orientações, roteiro, checklist, e os 5 temas (ficha rápida + resumo completo + autoteste). |
| `caderno_p1.html` | Página interativa gerada (abas Plano / Resumo / Questões / Simulado). Publicada em https://claude.ai/artifact/4syzuyRULTku5DeVDPjCwx (conta atual). |
| `0N_<tema>.md` | Resumo completo de cada tema (escrito por subagentes a partir dos PDFs). |
| `0N_<tema>_questoes.json` | Banco de questões de cada tema (84 no total). |
| `build/fichas/0N.md` | Fichas rápidas vindas do artifact "Plano de estudo" (WZBPTW6eZPpb5AXw3YLsbH), inseridas antes da seção 1 de cada resumo. |
| `build/extra_questoes.py` | 19 questões extras do Plano (exercícios P1–P10 + simulado relâmpago), mescladas no build → 103 questões. |
| `build/plano.json` | Roteiro, checklist "Na hora da prova" e "matéria em 6 linhas" (aba Plano). |
| `build/template.html` | Template do caderno (dados injetados em `/*__DATA__*/`; usa marked.js do cdnjs). |
| `build/intro.md` | Abertura do `RESUMO_P1.md`. |
| `build/build.py` | Gera `caderno_p1.html` e `RESUMO_P1.md`. |
| `build/verificacao/` | Scripts que conferiram as contas (buscas, A*, alfa-beta, AG, conferência do Plano). Obs.: dois agentes gravaram `gen.py`; o que ficou é só um deles. |

## Como regerar e republicar

```bash
cd IA/P1/estudo_P1
python3 build/build.py          # regenera caderno_p1.html e RESUMO_P1.md
```

Para republicar no Claude Code: publicar `caderno_p1.html` com a ferramenta Artifact passando `url: https://claude.ai/artifact/4syzuyRULTku5DeVDPjCwx` (precisa estar logado na mesma conta que criou; senão cria um artifact novo).

## Decisões e convenções importantes (conferidas no material)

- 8-puzzle: objetivo da atividade/artigo `1 2 3 / 8 _ 4 / 7 6 5`; slides do Prof. André usam `1 2 3 / 4 5 6 / 7 8 _`. A vazia nunca conta em h1/h2. Ordem dos movimentos: artigo E, D, S, I; atividade Cima, Baixo, Esquerda, Direita.
- Largura, custo uniforme e A*: teste de objetivo na retirada; desempate = quem entrou antes.
- Alfa-beta: poda quando α ≥ β (inclui igualdade).
- AG: x = mín + decimal·(máx − mín)/(2^b − 1); roleta = primeiro com acumulada ≥ r.
- Mapa de rotas do artigo: h(S) = 6, h(A) = 3, h(B) = 4, h(C) = 2.
- Commits sem coautoria do Claude (regra do CLAUDE.md global).

## Ideias pendentes (se quiser continuar)

- Mais questões de agentes com simulação numérica (só 2 do banco original + 1 do Plano).
- O link antigo `AZhj5XKkVGkeFf3fe2kzfT` era da outra conta; não é mais usado.
