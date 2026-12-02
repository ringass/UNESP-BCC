# Simulador BFS/DFS/UCS com as convencoes do material (Prof. Andre / artigo)
# - filhos examinados da esquerda para a direita
# - teste de objetivo na RETIRADA (salvo flag teste_geracao)
# - fronteira exibida com o PROXIMO A SAIR a esquerda
# - UCS: menor g; empate -> quem entrou ha mais tempo
import itertools

def kids(t, n):
    return [(c if isinstance(c, str) else c[0], 0 if isinstance(c, str) else c[1]) for c in t.get(n, [])]

def bfs(t, s, goals=()):
    fila = [(s, 0, [s])]; log = []
    while fila:
        n, g, cam = fila.pop(0)
        if n in goals:
            log.append((n, g, "OBJ")); return log, n, g, cam
        for c, w in kids(t, n): fila.append((c, g + w, cam + [c]))
        log.append((n, g, [x[0] for x in fila]))
    return log, None, None, None

def dfs(t, s, goals=(), limite=None):
    pilha = [(s, 0, [s], 0)]; log = []
    while pilha:
        n, g, cam, d = pilha.pop()
        if n in goals:
            log.append((n, g, "OBJ")); return log, n, g, cam
        if limite is None or d < limite:
            for c, w in reversed(kids(t, n)): pilha.append((c, g + w, cam + [c], d + 1))
        log.append((n, g, [x[0] for x in reversed(pilha)]))
    return log, None, None, None

def dfs_rec(t, n, goals=(), ordem=None):
    ordem.append(n)
    if n in goals: return True
    for c, _ in kids(t, n):
        if dfs_rec(t, c, goals, ordem): return True
    return False

def ucs(t, s, goals=(), teste_geracao=False, desempate="fifo"):
    cnt = itertools.count()
    fr = [(0, next(cnt), s, [s])]; log = []
    def key(x):
        if desempate == "fifo": return (x[0], x[1])
        if desempate == "alfa": return (x[0], x[2])
    while fr:
        fr.sort(key=key)
        g, _, n, cam = fr.pop(0)
        if not teste_geracao and n in goals:
            log.append((n, g, "OBJ")); return log, n, g, cam
        for c, w in kids(t, n):
            if teste_geracao and c in goals:
                log.append((n, g, f"GEROU OBJ {c}({g+w})")); return log, c, g + w, cam + [c]
            fr.append((g + w, next(cnt), c, cam + [c]))
        fr.sort(key=key)
        log.append((n, g, [f"{x[2]}({x[0]})" for x in fr]))
    return log, None, None, None

def show(nome, res, custo=True):
    log, n, g, cam = res
    print(f"--- {nome}")
    for i, (x, gx, fr) in enumerate(log, 1):
        lab = f"{x}({gx})" if custo else x
        print(f"  {i:2d} | {lab:8s} | " + (fr if isinstance(fr, str) else "[" + ", ".join(fr) + "]"))
    print(f"  ordem retirada: {', '.join(l[0] for l in log)}")
    print(f"  objetivo: {n}  custo: {g}  caminho: {' -> '.join(cam) if cam else None}")

T = {}
T['lista1'] = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F", "G"]}
T['lista3'] = {"S": [("A", 2), ("B", 1), ("C", 4)], "A": [("D", 5), ("E", 2)], "B": [("F", 2), ("G", 6)], "C": [("H", 1)]}
T['t1'] = {"A": ["B", "C", "D"], "B": ["E", "F"], "C": ["G"], "D": ["H", "I"], "E": ["J", "K"], "G": ["L"]}
T['t1c'] = {k: [(c, 1) for c in v] for k, v in T['t1'].items()}
T['t2'] = {"S": [("A", 2), ("B", 6), ("C", 3)], "A": [("D", 4), ("E", 1)], "B": [("G1", 9)], "C": [("F", 2)],
           "D": [("G3", 1)], "E": [("G2", 2)], "F": [("H", 5)]}
T['t3'] = {"S": [("A", 1), ("B", 2), ("C", 3)], "A": [("D", 2), ("Y", 3)], "B": [("X", 2), ("E", 1)], "C": [("Z", 1)], "D": [("W", 2)]}
T['t4'] = {"S": [("A", 1), ("B", 4)], "A": [("G1", 9), ("C", 2)], "C": [("G2", 2)], "B": [("D", 3)]}
T['t5'] = {"A": ["B", "C", "D"], "B": ["E", "F"], "C": ["G", "H", "I"], "D": ["J"], "F": ["K"], "H": ["L"]}
T['t6'] = {"S": [("A", 10), ("B", 1), ("E", 3)], "A": [("G1", 1)], "B": [("C", 1)], "C": [("D", 1)], "D": [("G2", 1)], "E": [("G3", 3)]}

if __name__ == "__main__":
    show("lista1 BFS", bfs(T['lista1'], "A"), False)
    show("lista1 DFS pilha", dfs(T['lista1'], "A"), False)
    o = []; dfs_rec(T['lista1'], "A", (), o); print("  dfs recursiva:", o)
    show("lista3 UCS", ucs(T['lista3'], "S", {"H"}))
    show("t1 BFS", bfs(T['t1'], "A", {"H", "K"}), False)
    show("t1 DFS", dfs(T['t1'], "A", {"H", "K"}), False)
    o = []; dfs_rec(T['t1'], "A", {"H", "K"}, o); print("  dfs recursiva:", o)
    show("t1c UCS custos 1", ucs(T['t1c'], "A", {"H", "K"}))
    show("t2 BFS", bfs(T['t2'], "S", {"G1", "G2", "G3"}))
    show("t2 DFS", dfs(T['t2'], "S", {"G1", "G2", "G3"}))
    show("t2 UCS", ucs(T['t2'], "S", {"G1", "G2", "G3"}))
    show("t3 UCS", ucs(T['t3'], "S", {"X", "Y"}))
    show("t3 UCS alfa", ucs(T['t3'], "S", {"X", "Y"}, desempate="alfa"))
    show("t3 BFS", bfs(T['t3'], "S", {"X", "Y"}))
    show("t4 UCS retirada", ucs(T['t4'], "S", {"G1", "G2"}))
    show("t4 UCS geracao", ucs(T['t4'], "S", {"G1", "G2"}, teste_geracao=True))
    show("t5 DFS", dfs(T['t5'], "A", {"L", "J"}), False)
    show("t5 BFS", bfs(T['t5'], "A", {"L", "J"}), False)
    show("t6 BFS", bfs(T['t6'], "S", {"G1", "G2", "G3"}))
    show("t6 DFS", dfs(T['t6'], "S", {"G1", "G2", "G3"}))
    show("t6 UCS", ucs(T['t6'], "S", {"G1", "G2", "G3"}))
    for l in range(0, 4):
        show(f"t1 DLS l={l} objetivo K", dfs(T['t1'], "A", {"K"}, limite=l), False)
