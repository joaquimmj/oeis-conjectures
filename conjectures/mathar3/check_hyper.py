# Contrôle indépendant : forme close calculée en entiers exacts (math.comb, Fraction) sur 300 termes, récurrence
# testée directement de proven_from à 299 ; forme close comparée aux données.
import json, re
from fractions import Fraction as Fr
from math import comb as C
import sympy as sp
from prove_all import E, parse_rec, n
F = {
 "A034267": lambda m: Fr(C(2*m, m + 1) * (m*m + m + 1), m + 2),
 "A060774": lambda m: 6*C(3*m, m) - 6*C(2*m, m),
 "A228329": lambda m: Fr(C(4*m, 2*m) * (3*m + 1), 2*m + 1),
 "A228330": lambda m: Fr(C(4*m, 2*m) * (15*m**3 + 15*m**2 + m - 1), (2*m + 1)*(4*m - 1)),
 "A228331": lambda m: Fr(C(2*m, m)**2 * (2*m + 1)*(3*m*m + m - 1), 2*m - 1),
 "A228333": lambda m: Fr(C(2*m, m)**2 * (2*m + 1)*(6*m**3 + 6*m*m - 1), 2*m - 1),
}
R = json.load(open("hyper_results.json")); bad = 0
for A, v in R.items():
    e = E[A]; d = [int(t) for t in e["data"].split(",")]; off = int(e["offset"].split(",")[0])
    a = {m: F[A](m) for m in range(0, 300)}
    for m in range(off, off + len(d)):
        if m >= v["form_from"]: assert a[m] == d[m - off], (A, m)
    for m in range(off, v["form_from"]): a[m] = d[m - off]        # termes initiaux hors forme close
    for o in v["out"]:
        terms = parse_rec(re.sub(r"\s*,\s*n\s*>=?\s*\d+", "", next(l for l in e["formula"] if l.startswith(o["rec"])).replace("^", "**").replace("recurrence:", "recurrence")))
        ok = all(sum(terms[k].subs(n, m) * a[m - k] for k in terms) == 0 for m in range(o["proved_from"], 300))
        print(A, "récurrence vérifiée en entiers pour", o["proved_from"], "≤ n < 300 :", ok); bad += not ok
print("échecs :", bad)
