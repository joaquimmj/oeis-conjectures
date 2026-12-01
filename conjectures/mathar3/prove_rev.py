# Quatrième passage : g.f. définies par réversion de série (ou composée avec Catalan/Motzkin), traduites à la main
# en équation algébrique P(x, Y) = 0 (dérivations dans proof.md), puis même preuve exacte que prove_all.
import json, re, signal
import sympy as sp
from prove_all import select_factor, dump_cert, E, prove, parse_rec, series_ok, x, Y, n, TO
B, C, t = sp.symbols("B C t")
def elim(P, Q, v): return sp.resultant(sp.expand(P), sp.expand(Q), v)
F1 = lambda u: u*(1 - u)
EQ = {
 "A085614": Y - 3*Y**2 + 2*Y**3 - x,                                       # Y = rév(x − 3x² + 2x³)
 "A158826": F1(F1(F1(Y))) - x,                                             # Y = rév(F₃)
 "A200312": (1 + x*Y**2)**2 - Y**2*(1 - 12*x**2*Y**2),                     # B = xY, B√(1−12B²) − B² = x
 "A218045": elim((2*x - B)**2 - B**2*(1 - 4*B - 4*B**2), B**2 - Y, B),     # A = B², B(1+√(1−4B−4B²))/2 = x
 "A368633": ((1 + 4*B - 6*B**2 - 2*x)**2 - (1 + 4*B - 4*B**2)).subs(B, x*Y),
 "A392211": (3 + 14*Y - 20*Y**2 - 8*x)**2 - 9*(1 + 4*Y - 4*Y**2),
 "A006605": x**2*Y**4 + x*Y**2 - Y + 1,                                    # B = xY, B/M(B) = x, M de Motzkin
 "A006343": elim(C - 1 - B*C**2, B**2*C - (B/x - 1), C).subs(B, x*Y),      # B = xY, B/(1 + B²C(B)) = x
 "A098746": elim(C - 1 - (B/(1 + B))*C**2, C*x*(1 + B) - B, C).subs(B, Y - 1),   # A = 1 + B
}
res = {}
for A, P in EQ.items():
    signal.alarm(300)
    try:
        e = E[A]; d = [int(v) for v in e["data"].split(",")]; off = int(e["offset"].split(",")[0])
        P = sp.numer(sp.together(sp.expand(P)))
        facs = [f for f, _ in sp.factor_list(P, x, Y)[1] if sp.degree(f, Y) > 0]
        fac = select_factor(facs, d, off, A)
        if fac is None: print(A, "| aucun facteur ne colle aux données"); continue
        out = []
        for rl in [l for l in e["formula"] if "onjectur" in l and "a(n-1)" in l]:
            terms = parse_rec(rl.replace("^", "**").replace("recurrence:", "recurrence")); n0 = max(terms)
            r = prove(fac, terms, d, n0 + off)
            m_ = re.search(r"(?:n >= |degré )(-?\d+)", r)
            npr = (int(m_.group(1)) if "n >=" in r else int(m_.group(1)) + 1) if m_ and not r.startswith("L(A) non") else None
            if npr is not None and npr < off + n0: npr = off + n0
            bad = [m for m in range(off + n0, off + len(d)) if sum(terms[k].subs(n, m) * d[m - off - k] for k in terms) != 0]
            out.append((r, npr, bad, rl[:110]))
        res[A] = dict(gf="(réversion, voir proof.md)", P=str(fac)[:300], offset=off, shift=0, out=out)
        print(A, "|", str(fac)[:60], "|", [(o[1], o[2][:4]) for o in out], flush=True)
    except TO: print(A, "| délai dépassé")
    finally: signal.alarm(0)
json.dump(res, open("results4.json", "w"), indent=1, ensure_ascii=False)
dump_cert("factor_cert.json")
