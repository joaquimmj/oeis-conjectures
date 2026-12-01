# Cinquième passage : g.f. de l'entrée transcrites à la main (formes que le lecteur automatique rate).
# Expression explicite -> P par algebraic_eq ; série auxiliaire G -> résultant. Même preuve exacte (prove).
import json, re, signal, sys
import sympy as sp
from prove_all import select_factor, dump_cert, E, prove, parse_rec, series_ok, algebraic_eq, x, Y, n, TO
G = sp.Symbol("G")
q2, s4 = sp.sqrt(1 - 4*x**2), sp.sqrt(1 - 4*x)
Cat = (1 - s4)/(2*x)
Mot = lambda t: (1 - t - sp.sqrt(1 - 2*t - 3*t**2))/(2*t**2)
cat = lambda t: (1 - sp.sqrt(1 - 4*t))/(2*t)
Sch = lambda t: (1 - t - sp.sqrt(1 - 6*t + t**2))/(2*t)
def via(expr_in_G, eqG):   # Y = expr(G), eqG(G) = 0
    return sp.resultant(sp.numer(sp.together(Y - expr_in_G)), sp.numer(sp.together(eqG)), G)
g_motz = G - 1 - x*G - x**2*G*(G - 1)
EXPL = {   # source : ligne de l'entrée (nom ou formule)
 "A071264": (1 + x*Cat**4)*Cat**3,                                            # nom
 "A071722": (1 + x**2*Cat**2)*Cat**3,                                         # nom
 "A108629": (1 + x - sp.sqrt(1 - 2*x - 3*x**2 - 4*x**3))/(2 + 2*x + 2*x**2),  # nom
 "A108630": (1 + x - sp.sqrt(1 - 2*x - 7*x**2 - 8*x**3 - 4*x**4))/(2*(1 + x + x**2)),   # nom
 "A182894": 1/(x + x**2 + sp.sqrt((1 + x + x**2)*(1 - 3*x + x**2))),
 "A182904": 1/sp.sqrt(1 - 2*x - x**2 - x**4 - 2*x**5 + x**6),
 "A191309": 2*x**2*(1 - q2)/(q2*(1 - 2*x + q2)**2),
 "A191313": x*(4*x - 1 + q2)/(q2*(1 - x)**2*(1 - 2*x + q2)),
 "A211278": (1 + sp.sqrt((1 + x)/(1 - 3*x)))/(1 - x)**2/2,
 "A162479": 1/((1 - x)*sp.sqrt(1 - 4*x/(1 - x)**4)),                         # nom
 "A157100": (1 + x)*cat(x*(1 - x**2)),
 "A103138": (1 - x*Sch(-x))*x*Sch(-x),
 "A072100": x*(sp.sqrt((1 + 2*x)/(1 - 2*x)) - 1)/(2*(1 - x)) - 1,
}
IMPL = {
 "A187256": G - 1 - 2*x*G - x**2*G*(G - 1),                                   # G = Y directement
 "A190160": sp.numer(sp.together(G - 1 - x*G - x**2*G*(x + (1 - x)**2*(G - x*G - 1))/(1 - x))),
 "A190163": via(x**5*G**2*(G - 1)**2/((1 - x)*(1 - x**2*G**2)), g_motz),
 "A186185": sp.resultant(sp.numer(sp.together(Y*(1 - x/(1 - x)*G) - 1)), sp.numer(sp.together(G - 1 - x/(1 - x)*G**3)), G),
}
def norm_rec(rl):
    # « Conjecture …: LHS = RHS. - _auteur_ » -> « Conjecture: LHS -(RHS) = 0 »
    t = re.sub(r"\s*,\s*n\s*>=?\s*\d+", "", rl.replace("^", "**").replace("recurrence:", "recurrence"))
    m = re.search(r"(?:recurrence|[Cc]onjecture:)\s*(.*?)\s*=\s*(.*?)\s*\.?\s*(?:-\s*_.*)?$", t)
    if m and m.group(2).strip() not in ("0", "0."):
        return "Conjecture: %s -(%s) = 0" % (m.group(1), m.group(2).rstrip(". "))
    return t
res = {}
def run(A, P):
    e = E[A]; d = [int(v) for v in e["data"].split(",")]; off0 = int(e["offset"].split(",")[0])
    P = sp.numer(sp.together(P.subs(G, Y) if P.has(G) else P))
    facs = [f for f, _ in sp.factor_list(P, x, Y)[1] if sp.degree(f, Y) > 0]
    for sh in (0, 1, -1, 2):
        off = off0 + sh
        if off < 0: continue
        fac = select_factor(facs, d, off, A)
        if fac is None: continue
        out = []
        for rl in [l for l in e["formula"] if "onjectur" in l and "a(n-1)" in l]:
            terms = parse_rec(norm_rec(rl)); n0 = max(terms)
            tsh = {k: sp.expand(p.subs(n, n - sh)) for k, p in terms.items()}
            r = prove(fac, tsh, d, n0 + off)
            m_ = re.search(r"(?:n >= |degré )(-?\d+)", r)
            npr = (int(m_.group(1)) if "n >=" in r else int(m_.group(1)) + 1) - sh if m_ and not r.startswith("L(A) non") else None
            if npr is not None and npr < off0 + n0: npr = off0 + n0
            bad = [m for m in range(off0 + n0, off0 + len(d)) if sum(terms[k].subs(n, m) * d[m - off0 - k] for k in terms) != 0]
            out.append((r, npr, bad, rl[:110]))
        res[A] = dict(gf="(transcrite, voir prove_man.py)", P=str(fac)[:300], offset=off0, shift=sh, out=out)
        print(A, "| décalage", sh, "|", [(o[1], o[2][:4]) for o in out], flush=True); return
    print(A, "| aucun facteur ne colle aux données", flush=True)
for A, ex in list(EXPL.items()) + list(IMPL.items()):
    signal.alarm(300)
    try: run(A, algebraic_eq(ex) if A in EXPL else IMPL[A])
    except TO: print(A, "| délai dépassé", flush=True)
    except Exception as ex2: print(A, "| erreur", str(ex2)[:70], flush=True)
    finally: signal.alarm(0)
# A108630 : la récurrence échoue avec l'offset de l'entrée (1) ; on prouve la forme décalée b(m) = a(m−1),
# c'est-à-dire la g.f. x·A(x) : P₂(x, Y) = numer P(x, Y/x).
e = E["A108630"]; d = [int(v) for v in e["data"].split(",")]
P2 = sp.numer(sp.together(algebraic_eq(EXPL["A108630"]).subs(Y, Y/x)))
fac = next(f for f, _ in sp.factor_list(P2, x, Y)[1] if sp.degree(f, Y) > 0 and series_ok(f, d, 2, 20))
rl = next(l for l in e["formula"] if "onjectur" in l)
terms = parse_rec(norm_rec(rl))
r = prove(fac, terms, d, 8)
bad1 = [m for m in range(7, 1 + len(d)) if sum(terms[k].subs(n, m) * d[m - 1 - k] for k in terms) != 0]
res["A108630"] = dict(gf="nom de l'entrée", P=str(fac)[:300], offset=1, shift=1, out=[(r, None, bad1, rl[:110])],
                      note="fausse telle qu'écrite (échoue en n = %s…) ; vraie pour b(m) = a(m−1) : %s" % (bad1[:3], r))
print("A108630 | telle qu'écrite : échecs", bad1[:5], "| décalée :", r)
json.dump(res, open("results5.json", "w"), indent=1, ensure_ascii=False)
dump_cert("factor_cert.json")
