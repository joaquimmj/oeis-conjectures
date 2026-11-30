# Contrôle indépendant du passage manuel : P recalculé (non factorisé), données prolongées à 120 termes par la
# récurrence (entiers ?), P(x, série) = 0 mod x^110. A108630 : forme décalée, série x·A(x).
import json, sys, sympy as sp
sys.argv = ["x"]
src = open("prove_man.py").read().split("for A, ex in list")[0]
exec(src)
from trunc import evalP
R = json.load(open("results5.json")); bad = 0
for A, v in R.items():
    e = E[A]; d = list(map(sp.Integer, e["data"].split(","))); off = v["offset"] + v["shift"]
    P = algebraic_eq(EXPL[A]) if A in EXPL else IMPL[A]
    P = sp.numer(sp.together(P.subs(G, Y) if P.has(G) else P))
    if A == "A108630": P = sp.numer(sp.together(P.subs(Y, Y/x)))
    ok = True
    for o in v["out"]:
        if o[1] is None and A != "A108630": continue
        terms = parse_rec(norm_rec(next(l for l in e["formula"] if l.startswith(o[3]))))
        a = list(d)
        while len(a) < 120:
            m = len(a) + off
            a.append(-sum(terms[k].subs(n, m) * a[m - off - k] for k in terms if k) / terms[0].subs(n, m))
        ok &= all(t.is_integer for t in a) and all(c == 0 for c in evalP(sp.expand(P), x, Y, [0] * off + a, 110))
    print(A, "OK" if ok else "ÉCHEC", flush=True); bad += not ok
print("échecs :", bad)
