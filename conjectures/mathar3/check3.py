# Contrôle indépendant du second passage : P reconstruit depuis la ligne g.f. de l'entrée, données prolongées à
# 120 termes par la récurrence prouvée (entiers ?), puis P(x, x^décalage·série) = 0 mod x^110.
import json, signal
import sympy as sp
from trunc import evalP
from prove_more import E, candidates, build, parse_rec, x, Y, n, TO
import re, sys
R = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "results2.json"))
for A in R:
    if R[A]["gf"].startswith("G.f.: ") and not any(l.startswith(R[A]["gf"][:60]) for l in E[A]["formula"]):
        E[A]["formula"] = [R[A]["gf"]] + E[A]["formula"]
bad = 0
for A, v in R.items():
    if not (v["out"] and all(o[1] is not None and all(m < o[1] for m in o[2]) for o in v["out"])): continue
    e = E[A]; d = [int(t) for t in e["data"].split(",")]; off = v["offset"]; sh = v["shift"]
    signal.alarm(600)
    try:
        P = None
        for kind, s, aux, _, gl in candidates(e):
            if gl[:200] != v["gf"]: continue
            try: P = build(kind, s, aux)
            except Exception: continue
            if P.has(Y) and P.free_symbols <= {x, Y}: break
        ok = True
        for o in v["out"]:
            terms = parse_rec(next(l for l in E[A]["formula"] if l.startswith(o[3])).replace("^", "**"))
            a = list(map(sp.Integer, d))
            while len(a) < 120:
                m = len(a) + off
                a.append(-sum(terms[k].subs(n, m) * a[m - off - k] for k in terms if k) / terms[0].subs(n, m))
            ser = [0] * (off + sh) + a
            ok &= all(t.is_integer for t in a) and all(c == 0 for c in evalP(P, x, Y, ser, 110))
        print(A, "OK" if ok else "ÉCHEC", flush=True); bad += not ok
    except TO: print(A, "délai dépassé"); bad += 1
    finally: signal.alarm(0)
print("échecs :", bad)
