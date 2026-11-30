# Contrôle indépendant des récurrences e.g.f. : 40 coefficients de l'e.g.f. (sympy.series sur la formule de l'entrée,
# écrite directement), comparés aux données puis à la suite prolongée par la récurrence.
import json, signal
import sympy as sp
from prove_all import E, parse_rec, n, TO
x = sp.Symbol("x")
F = {
 "A000704": sp.exp(x)*sp.cosh(x**2/2),
 "A000986": (1 - x)**sp.Rational(-1, 2)*sp.exp(-x - x**2/4 + x/(2*(1 - x))),
 "A002627": (sp.exp(x) - 1)/(1 - x),
 "A010845": sp.exp(x)/(1 - 3*x),
 "A080894": sp.exp((1 - x - sp.sqrt(1 - 2*x - 3*x**2))/(2*x)),
 "A227918": (sp.exp(x) - 4 + 4*sp.exp(-x))/(1 - x) - 1 + 2*x,
 "A272261": sp.exp(-1 + sp.sqrt(1 - 4*x))/sp.sqrt(1 - 4*x),
 "A278992": (1 + sp.sqrt(1 - 2*x))*(1 - 2*x)**sp.Rational(-1, 2)*sp.exp(-1 - x + sp.sqrt(1 - 2*x)) - (2 - x)*sp.exp(-x),
 "A111942": (1 - x/2)/sp.sqrt(1 - x**2/4)*sp.acos(1 - x**2/2),
}
R = json.load(open("egf_results.json"))
bad = 0
for A, v in R.items():
    if v["proved_from"] is None: continue
    e = E[A]; d = [int(t) for t in e["data"].split(",")]; off = int(e["offset"].split(",")[0])
    terms = parse_rec(next(l for l in e["formula"] if l.startswith(v["rec"])).replace("^", "**")); r = max(terms)
    signal.alarm(1200)
    try:
        N = 14
        ser = sp.series(F[A], x, 0, N).removeO()
        c = [sp.simplify(ser.coeff(x, m) * sp.factorial(m)) for m in range(N)]
        a = list(map(sp.Integer, d))
        while len(a) + off < N:
            m = len(a) + off
            a.append(-sum(terms[k].subs(n, m) * a[m - off - k] for k in terms if k) / terms[0].subs(n, m))
        ok = c[off:N] == a[:N - off]
        print(A, "e.g.f. = données prolongées par la récurrence (", N, "termes) :", ok, flush=True); bad += not ok
    except TO: print(A, "délai dépassé"); bad += 1
    finally: signal.alarm(0)
print("échecs :", bad)
