# -*- coding: utf-8 -*-
"""Tira do 'Final - Corrigido' o que o trabalho não usou: o Prophet (texto, linha do Quadro 1 e
referência) e as bibliotecas da Seção 6.3 que não estão no código (seaborn, scikit-learn, MUI).

Nas listas com 'a)' + tabulação, a troca é feita run a run: reescrever o parágrafo inteiro
apagaria o run <w:tab/> e grudaria a letra no texto.
"""
import sys

sys.path.insert(0, r"c:\Users\felip\OneDrive\Documentos\Estudos\TCC\TCC---Inventory-Forecasting\.claude\skills\artigo-tcc\scripts")
from docx_lib import Doc, q, text_of  # noqa: E402

d = Doc(sys.argv[1])


def par(contains):
    r = [p for p in d.paragraphs() if contains in text_of(p)]
    assert len(r) == 1, (contains, len(r))
    return r[0]


def troca_run(p, old, new):
    """Troca o texto de um run inteiro, preservando rPr, tabs e todos os outros runs."""
    for r in p.iter(q("r")):
        t = r.find(q("t"))
        if t is not None and t.text == old:
            t.text = new
            return
    raise AssertionError("run não encontrado: %r em %r" % (old, text_of(p)[:120]))


# ------------------------------------------------- 1. parágrafo do Prophet (5.7)
d.remove(par("Entre as ferramentas disponíveis, destaca-se o Prophet"))
print("ok: parágrafo do Prophet removido")

# ------------------------------------------------- 2. linha do Prophet no Quadro 1
tbl = next(t for t in d.root.iter(q("tbl"))
           if "Limitação para o problema da entidade" in "".join(x.text or "" for x in t.iter(q("t"))))
linhas = [tr for tr in Doc.rows(tbl) if "Prophet" in "".join(x.text or "" for x in tr.iter(q("t")))]
assert len(linhas) == 1, len(linhas)
tbl.remove(linhas[0])
print("ok: linha do Prophet removida do Quadro 1")

# ------------------------------------------------- 3. referência TAYLOR; LETHAM
d.remove(par("TAYLOR, S. J.; LETHAM, B."))
print("ok: referência TAYLOR; LETHAM removida")

# ------------------------------------------------- 4. 6.3 c): MUI não é usado no painel
troca_run(par("e bibliotecas do painel"), "MUI", "Radix UI")
print("ok: MUI -> Radix UI na Seção 6.3")

# ------------------------------------------------- 5. 6.3 d): seaborn e scikit-learn não são usados
p = par("análise exploratória e experimentos")
troca_run(p, "matplotlib", "statsmodels")
troca_run(p, "seaborn", "scipy")
troca_run(p, "scikit-learn", "matplotlib")
assert "statsmodels, scipy e matplotlib" in text_of(p), text_of(p)
print("ok: seaborn e scikit-learn fora da Seção 6.3")

# ------------------------------------------------- 6. MUI no Quadro 5 (arquitetura)
celulas = [tc for t in d.root.iter(q("tbl")) for tc in t.iter(q("tc"))
           if "MUI" in "".join(x.text or "" for x in tc.iter(q("t")))]
assert len(celulas) == 1, len(celulas)
alvo = celulas[0].findall(q("p"))[0]
for t in alvo.iter(q("t")):
    if t.text and "MUI" in t.text:
        t.text = t.text.replace("MUI", "Radix UI")
        break
else:
    raise AssertionError("MUI não encontrado na célula")
print("ok: MUI -> Radix UI no Quadro 5")

d.keep_captions_with_next()
d.save()
print("salvo")
