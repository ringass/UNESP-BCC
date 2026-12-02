"""Monta o artifact (caderno_p1.html) e o resumo único (RESUMO_P1.md).
Mescla: resumos dos temas + fichas rápidas do 'Plano de estudo' + questões extras + aba Plano."""
import json, pathlib, sys

BASE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "build"))
from extra_questoes import EXTRA  # noqa: E402

THEMES = [
    ("agentes", "Agentes", "01_agentes", "Agentes inteligentes", "01"),
    ("cega", "Busca cega", "02_busca_cega", "Busca cega", "02"),
    ("astar", "A* e heurísticas", "03_astar", "A* e heurísticas", "03"),
    ("adv", "Minimax e alfa-beta", "04_adversarial", "Busca adversarial", "04"),
    ("ag", "Algoritmos genéticos", "05_ag", "Algoritmos genéticos", "05"),
]


def merge_md(md: str, ficha: str) -> str:
    """Insere a ficha rápida logo antes da primeira seção '## ' do resumo."""
    lines = md.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("## "):
            return "\n".join(lines[:i] + [ficha.strip(), "", "---", ""] + lines[i:])
    return md + "\n\n" + ficha


themes = []
for key, name, stem, tema, fid in THEMES:
    md = (BASE / f"{stem}.md").read_text(encoding="utf-8")
    ficha = (BASE / "build" / "fichas" / f"{fid}.md").read_text(encoding="utf-8")
    qs = json.loads((BASE / f"{stem}_questoes.json").read_text(encoding="utf-8"))
    for q in EXTRA.get(key, []):
        qs.append({"tema": tema, **q})
    ids = [q["id"] for q in qs]
    assert len(ids) == len(set(ids)), f"ids repetidos em {key}"
    themes.append({"key": key, "name": name, "md": merge_md(md, ficha), "questions": qs})

plano = json.loads((BASE / "build" / "plano.json").read_text(encoding="utf-8"))
payload = json.dumps({"themes": themes, "plano": plano}, ensure_ascii=False).replace("</", "<\\/")
tpl = (BASE / "build" / "template.html").read_text(encoding="utf-8")
(BASE / "caderno_p1.html").write_text(tpl.replace("/*__DATA__*/", payload), encoding="utf-8")

# Markdown único para leitura
def plano_md(p):
    out = ["## Roteiro de estudo", "", "| Etapa | O quê | Tempo |", "|---|---|---|"]
    out += [f"| {r['titulo']} | {r['desc']} | {r['min']} min |" for r in p["roteiro"]]
    out += ["", "## Na hora da prova", ""] + [f"- [ ] {c}" for c in p["checklist"]]
    out += ["", "## A matéria toda em 6 linhas", ""] + [f"{i+1}. {l}" for i, l in enumerate(p["seis_linhas"])]
    return "\n".join(out)

intro = (BASE / "build" / "intro.md").read_text(encoding="utf-8")
parts = [intro, plano_md(plano)] + [t["md"] for t in themes]
(BASE / "RESUMO_P1.md").write_text("\n\n---\n\n".join(parts), encoding="utf-8")
print("ok", {t["key"]: len(t["questions"]) for t in themes}, sum(len(t["questions"]) for t in themes), "questões")
