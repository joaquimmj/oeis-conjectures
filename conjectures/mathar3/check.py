# Contrôle indépendant : développe chaque g.f. (sympy.series), compare aux données OEIS, puis calcule 120 termes par
# l'équation P (itération de Newton sur séries tronquées) et teste la récurrence sur n_pr..119.
import json, glob, re, signal
import sympy as sp
from prove_all import E, gf_exprs, parse_rec, algebraic_eq, x, Y, n
R = json.load(open("results.json"))
class TO(Exception): pass
signal.signal(signal.SIGALRM, lambda *a: (_ for _ in ()).throw(TO()))
bad = 0
for A, v in R.items():
    if not (v["out"] and all(o[1] is not None and all(m < o[1] for m in o[2]) for o in v["out"])): continue
    e = E[A]; d = [int(t) for t in e["data"].split(",")]; off = v["offset"]
    ex = next(ex for ex, gl in gf_exprs(e) if gl[:160] == v["gf"])
    signal.alarm(300)
    try:
        N = min(len(d), 25)
        s = sp.series(ex, x, 0, N + off).removeO()
        ok1 = [s.coeff(x, k + off) for k in range(N)] == d[:N]
        P = algebraic_eq(ex)   # équation non factorisée, recalculée
        ok2 = True
        if True:   # 120 termes : on prolonge les données par la récurrence prouvée et on vérifie P mod x^120
            for o in v["out"]:
                terms = parse_rec(o[3].replace("^", "**").replace("D-finite with recurrence", "").replace("D-finite with", ""))
                if terms is None: continue
                a = list(d)
                while len(a) < 120:
                    m = len(a) + off
                    c0 = terms[0].subs(n, m)
                    a.append(-sum(terms[k].subs(n, m) * a[m - off - k] for k in terms if k) / c0)
                Aser = sum(sp.Rational(t) * x**(k + off) for k, t in enumerate(a))
                r = sp.expand(P.subs(Y, Aser))
                ok2 &= all(r.coeff(x, k) == 0 for k in range(110)) and all(t == int(t) for t in a)
        print(A, "g.f. = données :", ok1, "| P(série prolongée) = 0 mod x^110 :", ok2, flush=True)
        bad += not (ok1 and ok2)
    except TO: print(A, "délai dépassé"); bad += 1
    finally: signal.alarm(0)
print("échecs :", bad)
