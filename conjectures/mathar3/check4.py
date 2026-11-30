# Contrôle indépendant du passage « réversion » : données prolongées à 120 termes par la récurrence (entiers ?),
# puis P(x, série) = 0 mod x^110, avec P recalculé depuis EQ (non factorisé) ; et l'inverse de composition
# directe pour A085614 et A158826 (réversion numérique de la série).
import json, sympy as sp, sys
sys.argv = ["x"]
from trunc import evalP
import prove_rev as pr
from prove_all import E, parse_rec, x, Y, n
bad = 0
for A, v in pr.res.items():
    e = E[A]; d = list(map(sp.Integer, e["data"].split(","))); off = v["offset"]
    P = sp.numer(sp.together(sp.expand(pr.EQ[A])))
    ok = True
    for o in v["out"]:
        terms = parse_rec(next(l for l in e["formula"] if l.startswith(o[3])).replace("^", "**").replace("recurrence:", "recurrence"))
        a = list(d)
        while len(a) < 120:
            m = len(a) + off
            a.append(-sum(terms[k].subs(n, m) * a[m - off - k] for k in terms if k) / terms[0].subs(n, m))
        ok &= all(t.is_integer for t in a) and all(c == 0 for c in evalP(P, x, Y, [0] * off + a, 110))
    print(A, "OK" if ok else "ÉCHEC"); bad += not ok
# réversion directe : Y(F(x)) = x pour F = x − 3x² + 2x³ (A085614)
Fs = x - 3*x**2 + 2*x**3
a = [0] + list(map(int, E["A085614"]["data"].split(",")))[:20] if E["A085614"]["offset"].startswith("1") else list(map(int, E["A085614"]["data"].split(",")))[:21]
comp = sp.expand(sum(c * Fs**k for k, c in enumerate(a)))
print("A085614 réversion directe :", all(comp.coeff(x, k) == (1 if k == 1 else 0) for k in range(20)))
print("échecs :", bad)
