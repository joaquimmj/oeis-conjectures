# Deuxième passage (lot 13 bis) : g.f. données sous forme d'équation (« satisfies »), avec série auxiliaire
# (« where g = ... »), formes enchaînées « a = b », décalage d'offset. Même preuve exacte que prove_all.py.
import json, re, signal
import sympy as sp
from prove_all import select_factor, dump_cert, E, targets, algebraic_eq, series_ok, prove, parse_rec, x, Y, n, TR, CAT, MOT, TO
from sympy.parsing.sympy_parser import parse_expr
R1 = json.load(open("results.json"))
G = sp.Symbol("G")
LOC = {"x": x, "z": x, "c": CAT, "M": MOT, "sqrt": sp.sqrt, "G": G}

def clean(t):
    t = t.replace("[", "(").replace("]", ")").replace("^", "**")
    t = re.sub(r"\b(A|G|f|g)\*\*(\d)\(x\)", r"\1(x)**\2", t)          # A^3(x) -> A(x)^3
    t = re.sub(r"\b(A|G|f)\((x|z)\)", "Y", t)
    t = re.sub(r"\bg\((x|z)\)", "g", t)
    return t.strip().rstrip(".;,")

def P_of(text):
    t = clean(text)
    return parse_expr(t, local_dict={**LOC, "Y": Y, "g": sp.Symbol("g")}, transformations=TR)

def candidates(e):
    for l in e.get("formula") or []:
        if "onjectur" in l or re.search(r"Sum|Product|exp|log|hypergeom|serreverse|[Rr]eversion|continued|arcsin|cos|sin\(", l): continue
        body = re.sub(r"\s*-\s*_[^_]+_.*$", "", l)
        shift = -1 if "offset 0 instead of 1" in l else 0
        body = re.sub(r"\(with offset[^)]*\)", "", body)
        aux = None
        m = re.search(r"where\s+g\s*=\s*(?:g\((?:x|z)\)\s*satisfies\s*)?(g\s*=\s*)?(.*)$", body) or re.search(r"where g\(x\)\s*=\s*(.*)$", body)
        if m:
            rhs = m.group(m.lastindex).split(" (")[0]
            aux = (rhs, bool(m.lastindex == 2 and m.group(1)) or "satisfies" in m.group(0))
            body = body[:m.start()]
        mm = re.match(r"\s*(?:O\.)?G\.f\.?\s*(?:[A-Za-z]\((?:x|z)\)\s*)?(:|=)?\s*(.*)", body)
        eqs = []
        if mm and "satisf" not in body:
            for side in re.split(r"\s=\s", mm.group(2)):
                eqs.append(("expr", side))
        ms = re.search(r"satisf(?:ies|y)\s*:?\s*(.*)$", body)
        if ms: eqs.append(("eq", ms.group(1)))
        for kind, s in eqs:
            s = re.split(r"\.\s+[A-Z]|\s+\(See|\s+with c|\s+where", s)[0]
            if re.search(r"[a-wyA-FH-XZ]{2,}", s.replace("sqrt", "")): continue
            yield kind, s, aux, shift, l

def build(kind, s, aux):
    if kind == "expr": P = sp.numer(sp.together(Y - P_of(s)))
    else:
        l, r = clean(s).split("=") if "=" in s else (clean(s), "0")
        P = sp.numer(sp.together(parse_expr(l, local_dict={**LOC, "Y": Y, "g": sp.Symbol("g")}, transformations=TR)
                                 - parse_expr(r, local_dict={**LOC, "Y": Y, "g": sp.Symbol("g")}, transformations=TR)))
    g = sp.Symbol("g")
    if P.has(g):
        rhs, is_eq = aux
        Q = sp.numer(sp.together(g - P_of(rhs))) if not is_eq else sp.numer(sp.together(g - P_of(rhs)))
        Q = algebraic_eq(P_of(rhs)).subs(Y, g) if not is_eq and P_of(rhs).has(sp.sqrt(2)) else Q
        if any(isinstance(p, sp.Pow) and isinstance(p.exp, sp.Rational) and p.exp.q > 1 for p in sp.sympify(Q).atoms(sp.Pow)):
            Q = algebraic_eq(P_of(rhs)).subs(Y, g)
        P = sp.resultant(sp.expand(P), sp.expand(Q), g)
    rads = sorted({p for p in sp.sympify(P).atoms(sp.Pow) if isinstance(p.exp, sp.Rational) and p.exp.q > 1}, key=sp.count_ops)
    for i, p in enumerate(rads):   # élimination de chaque radical b^(u/q) : r^q = b, résultant en r
        r = sp.Symbol("rr%d" % i)
        P = sp.numer(sp.together(sp.sympify(P).xreplace({q: r**int(q.exp * q.exp.q) for q in rads if q.base == p.base})))
        P = sp.resultant(sp.expand(P), sp.expand(r**p.exp.q - p.base), r)
        if not P.has(*[q for q in rads if q.base != p.base]): pass
    return sp.expand(P)

res = {}
def handle(A):
    e = E[A]
    d = [int(v) for v in e["data"].split(",")]; off0 = int(e["offset"].split(",")[0])
    recs = [l for l in e["formula"] if "onjectur" in l and "a(n-1)" in l]
    for kind, s, aux, shift, gl in candidates(e):
        try: P = build(kind, s, aux)
        except TO: raise
        except Exception: continue
        if not P.has(Y): continue
        for sh in (0, shift, 1, -1):
            off = off0 + sh
            if off < 0: continue
            facs = [f for f, _ in sp.factor_list(P, x, Y)[1] if sp.degree(f, Y) > 0]
            fac = select_factor(facs, d, off, A)
            if fac is None: continue
            out = []
            for rl in recs:
                terms = parse_rec(rl.replace("^", "**"))
                if not terms: continue
                n0 = max(terms)
                # la g.f. est Σ a(n) x^(n+sh) : on prouve la récurrence décalée b(m) = a(m - sh)
                tsh = {k: sp.expand(p.subs(n, n - sh)) for k, p in terms.items()}
                r = prove(fac, tsh, d, n0 + off)
                m_ = re.search(r"(?:n >= |degré )(-?\d+)", r)
                npr = (int(m_.group(1)) if "n >=" in r else int(m_.group(1)) + 1) - sh if m_ and not r.startswith("L(A) non") else None
                if npr is not None and npr < off0 + n0: npr = off0 + n0
                bad = [m for m in range(off0 + n0, off0 + len(d)) if sum(terms[k].subs(n, m) * d[m - off0 - k] for k in terms) != 0]
                out.append((r, npr, bad, rl[:110]))
            res[A] = dict(gf=gl[:200], kind=kind, shift=sh, P=str(fac)[:300], offset=off0, out=out)
            print(A, "|", gl[:60], "| décalage", sh, "|", [(o[1], o[2][:5]) for o in out], flush=True)
            return

if __name__ == "__main__":
    import sys, os
    only = sys.argv[1:]
    if only and os.path.exists("results2.json"): res.update(json.load(open("results2.json")))
    for A in (only or targets):
        if A in R1: continue
        signal.alarm(150)
        try: handle(A)
        except TO: print(A, "| délai dépassé", flush=True)
        except Exception as ex: print(A, "| erreur", str(ex)[:60], flush=True)
        finally: signal.alarm(0)
    json.dump(res, open("results2.json", "w"), indent=1, ensure_ascii=False)
    dump_cert("factor_cert.json")
    ok = [A for A, v in res.items() if v["out"] and all(o[1] is not None and all(m < o[1] for m in o[2]) for o in v["out"])]
    print(len(res), "avec équation exploitable ;", len(ok), "prouvées :", " ".join(ok))
