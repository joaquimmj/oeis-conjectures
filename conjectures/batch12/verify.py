# Lot 12 : anciennes conjectures (2004–2012) de forme close. Récurrences de Mathar via precalg.prove (réduction exacte
# de L(A) dans Q(x)[Y]/(P)), plus contrôles directs depuis les définitions.
import json, glob, sys
from math import comb, factorial
from fractions import Fraction as Fr
import sympy as sp
sys.path.insert(0, "../precalg")
from verify import prove, parse_rec, check_data, x, Y, n
E = {}
for f in glob.glob("../crawl/raw_*.json"): E.update(json.load(open(f)))
data = lambda A: [int(v) for v in E[A]["data"].split(",")]
rec = lambda A: next(l for l in E[A]["formula"] if "onjecture" in l and "a(n-1)" in l)

# équations algébriques (dérivation dans proof.md) et définitions directes pour contrôle
EQ = {
 "A047098": ((8*x - 1)*Y**3 - Y**2 + Y + 1, lambda m: 2*comb(3*m, m) - sum(comb(3*m, k) for k in range(m + 1))),
 "A025756": ((3 - 2*Y)**3 - (1 - 9*x)*Y**3, None),
 "A054341": (((1 - 2*x)*Y - 1)**2 - Y*((1 - 2*x)*Y - 1) + x**2*Y**2, None),
 "A048775": ((2*x*(Y*(1 - x)**2 + 1) + (1 - x)**2)**2*(1 - 4*x) - (1 - x)**4, lambda m: comb(2*m + 1, m + 1) - (m + 1)),
}
for A, (P, direct) in EQ.items():
    d = data(A); off = int(E[A]["offset"].split(",")[0])
    if direct: assert [direct(m) for m in range(off, off + len(d))] == d, A
    ok, uniq = check_data(sp.expand(P), d, min(len(d), 25), off)
    terms = parse_rec(rec(A).replace("^", "**"))
    res = prove(sp.expand(P), terms, d, max(terms) + off)
    dd = all(sum(terms[k].subs(n, m) * d[m - off - k] for k in terms) == 0 for m in range(off + max(terms), off + len(d)))
    print(A, "| équation/données", ok, "| P_Y(0) != 0" if uniq else "| P_Y(0) = 0 (racine série unique, voir proof.md)", "|", res, "| données", dd)
    assert ok and dd and res.startswith("prouvée")

# A025756 : la g.f. 3/(2+(1-9x)^(1/3)) satisfait bien P (série exacte)
N = 30
u = [Fr(1)]
for k in range(1, N): u.append(u[-1] * (Fr(1, 3) - (k - 1)) / k * (-9))   # (1-9x)^(1/3)
den = [Fr(2) + u[0]] + u[1:]
inv = [1 / den[0]]
for k in range(1, N): inv.append(-sum(den[j] * inv[k - j] for j in range(1, k + 1)) / den[0])
dV = data("A025756"); assert [3 * c for c in inv][:len(dV)] == dV[:N]

# A002104 : e.g.f. -log(1-x) e^x ; a(n) = Σ_{k=1..n} n!/(k (n-k)!) ; récurrence de Mathar pour n >= 2
a = [sum(Fr(factorial(m), k * factorial(m - k)) for k in range(1, m + 1)) for m in range(60)]
assert a[:len(data("A002104"))] == data("A002104")
assert all(a[m] - (m + 1)*a[m-1] + 2*(m - 1)*a[m-2] - (m - 2)*(a[m-3] if m >= 3 else 0) == 0 for m in range(2, 60))
print("A002104 | récurrence vérifiée n = 2..59 (preuve : EDO (1-x)f'' - (3-2x)f' + (2-x)f = 0)")

# A008676 : nombre de (i, j) >= 0 avec 3i + 5j = n, contre floor(2(n+3)/3) - floor(3(n+3)/5)
cnt = lambda m: sum(1 for j in range(m // 5 + 1) if (m - 5*j) % 3 == 0)
assert all(cnt(m) == (2*(m + 3)) // 3 - (3*(m + 3)) // 5 for m in range(3000))
assert [cnt(m) for m in range(len(data("A008676")))] == data("A008676")
print("A008676 | formule de Layman vérifiée n < 3000 (preuve : a(n+15) = a(n) + 1 des deux côtés, base n < 15)")

# A057083 : coefficients de (1-M)^n dans Z[M]/(M^3-1), z(n+2) = a(n) ; et A057681, A057682
c = [(1, 0, 0)]
for _ in range(60): c0, c1, c2 = c[-1]; c.append((c0 - c2, c1 - c0, c2 - c1))
a5 = [1, 3]
for m in range(2, 60): a5.append(3*a5[-1] - 3*a5[-2])
assert [c[m + 2][2] for m in range(58)] == a5[:58] and a5[:len(data("A057083"))] == data("A057083")
assert all(c[m][0] == sum((-1)**k * comb(m, 3*k) for k in range(m // 3 + 1)) and
           c[m][1] == -sum((-1)**k * comb(m, 3*k + 1) for k in range(m // 3 + 1)) for m in range(60))
print("A057083 | conjecture de Sykora vérifiée n < 58")
