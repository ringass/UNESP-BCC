"""Biblioteca de apoio -- Busca Adversarial (Minimax e Poda Alfa-Beta).

Contém:
  - Jogo da Velha completo (estado, ações, resultado, minimax, alfa-beta,
    verificação exaustiva de que o Minimax nunca perde).
  - Um motor de "árvore de jogo abstrata" (dicionário aninhado) usado para
    reproduzir a árvore canônica do AIMA (Fig. 5.2) e a variante usada na
    atividade em sala, com minimax e alfa-beta instrumentados (contagem de
    nós visitados).
  - Uma árvore sintética maior (determinística, sem aleatoriedade "de
    verdade" -- usa random.Random com semente fixa só para gerar os valores
    das folhas uma única vez) para comparar o crescimento de nós explorados
    por minimax puro vs. alfa-beta, e para demonstrar corte de profundidade
    com avaliação heurística imperfeita (efeito do horizonte).

Nenhuma dependência externa além da biblioteca padrão.
"""
import random
from itertools import count

# ----------------------------------------------------------------------
# 1. Jogo da Velha
# ----------------------------------------------------------------------

VAZIO = " "
LINHAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # linhas
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # colunas
    (0, 4, 8), (2, 4, 6),              # diagonais
]


def novo_tabuleiro():
    return (VAZIO,) * 9


def jogador_da_vez(tab):
    x = tab.count("X")
    o = tab.count("O")
    return "X" if x == o else "O"


def acoes(tab):
    return [i for i, c in enumerate(tab) if c == VAZIO]


def resultado(tab, a):
    novo = list(tab)
    novo[a] = jogador_da_vez(tab)
    return tuple(novo)


def vencedor(tab):
    for (a, b, c) in LINHAS:
        if tab[a] != VAZIO and tab[a] == tab[b] == tab[c]:
            return tab[a]
    return None


def eh_terminal(tab):
    return vencedor(tab) is not None or VAZIO not in tab


def utilidade(tab):
    """Utilidade do ponto de vista de MAX ('X'): +1 vitória de X, -1 vitória de O, 0 empate."""
    v = vencedor(tab)
    if v == "X":
        return 1
    if v == "O":
        return -1
    return 0


def minimax_decisao(tab, contador=None):
    """Retorna (valor, acao_otima). Se `contador` (lista de 1 int) for passado,
    incrementa a cada nó visitado."""
    if contador is not None:
        contador[0] += 1
    if eh_terminal(tab):
        return utilidade(tab), None
    vez = jogador_da_vez(tab)
    melhor_valor = -2 if vez == "X" else 2
    melhor_acao = None
    for a in acoes(tab):
        v, _ = minimax_decisao(resultado(tab, a), contador)
        if (vez == "X" and v > melhor_valor) or (vez == "O" and v < melhor_valor):
            melhor_valor, melhor_acao = v, a
    return melhor_valor, melhor_acao


def alphabeta_decisao(tab, alfa=-2, beta=2, contador=None):
    """Minimax com poda alfa-beta. Mesma interface de minimax_decisao."""
    if contador is not None:
        contador[0] += 1
    if eh_terminal(tab):
        return utilidade(tab), None
    vez = jogador_da_vez(tab)
    if vez == "X":
        v, melhor_acao = -2, None
        for a in acoes(tab):
            v2, _ = alphabeta_decisao(resultado(tab, a), alfa, beta, contador)
            if v2 > v:
                v, melhor_acao = v2, a
                alfa = max(alfa, v)
            if v >= beta:
                break
        return v, melhor_acao
    else:
        v, melhor_acao = 2, None
        for a in acoes(tab):
            v2, _ = alphabeta_decisao(resultado(tab, a), alfa, beta, contador)
            if v2 < v:
                v, melhor_acao = v2, a
                beta = min(beta, v)
            if v <= alfa:
                break
        return v, melhor_acao


def imprime_tabuleiro(tab):
    linhas = [tab[0:3], tab[3:6], tab[6:9]]
    return "\n".join(" | ".join(c if c != VAZIO else "." for c in linha) for linha in linhas)


def verificar_nunca_perde(tab=None, estrategia_x=minimax_decisao, _cache=None):
    """Verificação exaustiva: X segue `estrategia_x` (recomputada a cada jogada);
    O é tratado de forma ADVERSARIAL -- exploramos TODAS as suas jogadas possíveis,
    não apenas a ótima. Retorna (nunca_perdeu: bool, num_terminais_verificados: int,
    piores_utilidades_encontradas: set)."""
    if tab is None:
        tab = novo_tabuleiro()
    terminais = [0]
    utilidades_vistas = set()

    def explorar(estado):
        if eh_terminal(estado):
            terminais[0] += 1
            utilidades_vistas.add(utilidade(estado))
            return
        vez = jogador_da_vez(estado)
        if vez == "X":
            _, a_otima = estrategia_x(estado)
            explorar(resultado(estado, a_otima))
        else:
            # adversário hostil: tenta TODAS as jogadas possíveis, não só a ótima
            for a in acoes(estado):
                explorar(resultado(estado, a))

    explorar(tab)
    nunca_perdeu = -1 not in utilidades_vistas
    return nunca_perdeu, terminais[0], utilidades_vistas


# ----------------------------------------------------------------------
# 2. Árvore de jogo abstrata (para a árvore canônica do AIMA e variantes)
# ----------------------------------------------------------------------

class NoJogo:
    """Nó de uma árvore de jogo abstrata. `tipo` em {"MAX", "MIN", "TERMINAL"}."""

    def __init__(self, tipo, valor=None, filhos=None, rotulo=""):
        self.tipo = tipo            # Max, Min ou Terminal
        self.valor = valor          # só para TERMINAL (folhas)
        self.filhos = filhos or []  # lista de NoJogo
        self.rotulo = rotulo        # nome do nó (B, C, D...)


def arvore_canonica_aima():
    """Reproduz a Figura 5.2 de Russell & Norvig: folhas sob B=(3,12,8),
    sob C=(2,4,6), sob D=(14,5,2)."""
    B = NoJogo("MIN", filhos=[NoJogo("TERMINAL", v, rotulo=f"b{i+1}") for i, v in enumerate([3, 12, 8])], rotulo="B")
    C = NoJogo("MIN", filhos=[NoJogo("TERMINAL", v, rotulo=f"c{i+1}") for i, v in enumerate([2, 4, 6])], rotulo="C")
    D = NoJogo("MIN", filhos=[NoJogo("TERMINAL", v, rotulo=f"d{i+1}") for i, v in enumerate([14, 5, 2])], rotulo="D")
    raiz = NoJogo("MAX", filhos=[B, C, D], rotulo="raiz")
    for no, nome in zip(raiz.filhos, ["a1", "a2", "a3"]):
        no.rotulo_aresta = nome
    return raiz


def arvore_atividade_sala():
    """Variante usada na atividade manual: folhas sob B=(5,9,3), C=(4,2,11), D=(1,8,6)."""
    B = NoJogo("MIN", filhos=[NoJogo("TERMINAL", v) for v in [5, 9, 3]], rotulo="B")
    C = NoJogo("MIN", filhos=[NoJogo("TERMINAL", v) for v in [4, 2, 11]], rotulo="C")
    D = NoJogo("MIN", filhos=[NoJogo("TERMINAL", v) for v in [1, 8, 6]], rotulo="D")
    raiz = NoJogo("MAX", filhos=[B, C, D], rotulo="raiz")
    return raiz


def minimax_no(no, contador=None):
    if contador is not None:
        contador[0] += 1
    if no.tipo == "TERMINAL":
        return no.valor
    valores = [minimax_no(f, contador) for f in no.filhos]
    return max(valores) if no.tipo == "MAX" else min(valores)


def alphabeta_no(no, alfa=float("-inf"), beta=float("inf"), contador=None, podados=None):
    """Retorna o valor minimax do nó. `podados`, se for uma lista, recebe os
    rótulos dos filhos que NÃO precisaram ser avaliados (poda real)."""
    if contador is not None:
        contador[0] += 1
    if no.tipo == "TERMINAL":
        return no.valor
    if no.tipo == "MAX":
        v = float("-inf")
        for i, f in enumerate(no.filhos):
            v2 = alphabeta_no(f, alfa, beta, contador, podados)
            v = max(v, v2)
            alfa = max(alfa, v)
            if v >= beta:
                if podados is not None:
                    podados.extend(g.rotulo or str(g.valor) for g in no.filhos[i + 1:])
                break
        return v
    else:
        v = float("inf")
        for i, f in enumerate(no.filhos):
            v2 = alphabeta_no(f, alfa, beta, contador, podados)
            v = min(v, v2)
            beta = min(beta, v)
            if v <= alfa:
                if podados is not None:
                    podados.extend(g.rotulo or str(g.valor) for g in no.filhos[i + 1:])
                break
        return v


# ----------------------------------------------------------------------
# 3. Árvore sintética maior: crescimento de nós (minimax vs. alfa-beta)
#    e demonstração de corte de profundidade com avaliação heurística
#    imperfeita (efeito do horizonte).
# ----------------------------------------------------------------------

def gera_arvore_sintetica(profundidade, ramificacao=3, semente=42):
    """Árvore MAX/MIN alternada, totalmente determinística (semente fixa),
    DECLARADA COMO SINTÉTICA -- não representa nenhum jogo real. Usada só
    para medir crescimento de nós e ilustrar corte de profundidade."""
    rng = random.Random(semente)

    def construir(d, tipo):
        if d == 0:
            return NoJogo("TERMINAL", valor=rng.randint(-10, 10))
        proximo_tipo = "MIN" if tipo == "MAX" else "MAX"
        filhos = [construir(d - 1, proximo_tipo) for _ in range(ramificacao)]
        return NoJogo(tipo, filhos=filhos)

    return construir(profundidade, "MAX")


def avaliacao_heuristica_media(no, profundidade_vista=1):
    """Avaliação heurística DELIBERADAMENTE simplista: olha só alguns níveis
    abaixo do corte e devolve a média dos valores vistos -- pode errar
    exatamente como o valor material do xadrez erra em posições não
    quiescentes (efeito do horizonte)."""
    def coletar(n, d):
        if n.tipo == "TERMINAL" or d == 0:
            if n.tipo == "TERMINAL":
                return [n.valor]
            return [0]
        valores = []
        for f in n.filhos:
            valores.extend(coletar(f, d - 1))
        return valores

    vistos = coletar(no, profundidade_vista)
    return sum(vistos) / len(vistos) if vistos else 0


def h_minimax_no(no, profundidade_corte, avaliacao, contador=None, profundidade_atual=0):
    """H-MINIMAX: igual a minimax_no, mas corta em `profundidade_corte` e
    usa `avaliacao(no)` no lugar da utilidade real."""
    if contador is not None:
        contador[0] += 1
    if no.tipo == "TERMINAL":
        return no.valor
    if profundidade_atual >= profundidade_corte:
        return avaliacao(no)
    valores = [
        h_minimax_no(f, profundidade_corte, avaliacao, contador, profundidade_atual + 1)
        for f in no.filhos
    ]
    return max(valores) if no.tipo == "MAX" else min(valores)


# ----------------------------------------------------------------------
# 4. MiniLig4 -- versão reduzida do Connect Four (Lig4), só para a Seção
#    "novo caso" do notebook de solução. Tabuleiro 4 colunas x 3 linhas,
#    vence quem conectar 3 em linha/coluna/diagonal. É uma escala didática
#    MENOR que o Lig4 real (7x6, conecte 4) -- usada apenas para rodar
#    minimax/alfa-beta de verdade em tempo razoável; os números do Lig4
#    real (fator 7, até 42 jogadas) na Missão Final continuam sendo uma
#    estimativa de ordem de grandeza, não uma busca executada.
# ----------------------------------------------------------------------

ML_LARGURA, ML_ALTURA, ML_CONECTE = 4, 3, 3


def ml_novo_tabuleiro():
    return tuple(() for _ in range(ML_LARGURA))


def ml_jogador_da_vez(cols):
    n = sum(len(c) for c in cols)
    return "X" if n % 2 == 0 else "O"


def ml_acoes(cols):
    return [i for i, c in enumerate(cols) if len(c) < ML_ALTURA]


def ml_resultado(cols, coluna):
    j = ml_jogador_da_vez(cols)
    novas = list(cols)
    novas[coluna] = cols[coluna] + (j,)
    return tuple(novas)


def _ml_grade(cols):
    g = [[None] * ML_LARGURA for _ in range(ML_ALTURA)]
    for c, col in enumerate(cols):
        for r, v in enumerate(col):
            g[r][c] = v
    return g


def ml_vencedor(cols):
    g = _ml_grade(cols)
    for (dr, dc) in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        for r in range(ML_ALTURA):
            for c in range(ML_LARGURA):
                v = g[r][c]
                if v is None:
                    continue
                ok = True
                for k in range(1, ML_CONECTE):
                    rr, cc = r + dr * k, c + dc * k
                    if not (0 <= rr < ML_ALTURA and 0 <= cc < ML_LARGURA) or g[rr][cc] != v:
                        ok = False
                        break
                if ok:
                    return v
    return None


def ml_eh_terminal(cols):
    return ml_vencedor(cols) is not None or all(len(c) == ML_ALTURA for c in cols)


def ml_utilidade(cols):
    v = ml_vencedor(cols)
    return 1 if v == "X" else (-1 if v == "O" else 0)


def ml_minimax_decisao(cols, contador=None):
    if contador is not None:
        contador[0] += 1
    if ml_eh_terminal(cols):
        return ml_utilidade(cols), None
    j = ml_jogador_da_vez(cols)
    melhor_v = -2 if j == "X" else 2
    melhor_a = None
    for a in ml_acoes(cols):
        v, _ = ml_minimax_decisao(ml_resultado(cols, a), contador)
        if (j == "X" and v > melhor_v) or (j == "O" and v < melhor_v):
            melhor_v, melhor_a = v, a
    return melhor_v, melhor_a


def ml_alphabeta_decisao(cols, alfa=-2, beta=2, contador=None):
    if contador is not None:
        contador[0] += 1
    if ml_eh_terminal(cols):
        return ml_utilidade(cols), None
    j = ml_jogador_da_vez(cols)
    if j == "X":
        v, ma = -2, None
        for a in ml_acoes(cols):
            v2, _ = ml_alphabeta_decisao(ml_resultado(cols, a), alfa, beta, contador)
            if v2 > v:
                v, ma = v2, a
                alfa = max(alfa, v)
            if v >= beta:
                break
        return v, ma
    else:
        v, ma = 2, None
        for a in ml_acoes(cols):
            v2, _ = ml_alphabeta_decisao(ml_resultado(cols, a), alfa, beta, contador)
            if v2 < v:
                v, ma = v2, a
                beta = min(beta, v)
            if v <= alfa:
                break
        return v, ma


def ml_imprime(cols):
    g = _ml_grade(cols)
    linhas = []
    for r in reversed(range(ML_ALTURA)):
        linhas.append(" | ".join(g[r][c] if g[r][c] else "." for c in range(ML_LARGURA)))
    return "\n".join(linhas)
