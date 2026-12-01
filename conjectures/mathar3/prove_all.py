# Récurrences P-finies conjecturées (surtout R. J. Mathar) pour des entrées dont une g.f. explicite algébrique
# (radicaux) est donnée : P(x, Y) obtenu par résultants (élimination des radicaux), facteur irréductible satisfait par
# la série des données, puis réduction exacte de L(A) modulo P (precalg.prove).
import json, glob, re, sys, signal
class TO(Exception): pass
def _al(*a): raise TO()
signal.signal(signal.SIGALRM, _al)
import sympy as sp
sys.path.insert(0, "../precalg")
from verify import prove, parse_rec, x, Y, n, TR
from sympy.parsing.sympy_parser import parse_expr
_t = sp.Symbol('t')
CAT = sp.Lambda(_t, (1 - sp.sqrt(1 - 4*_t)) / (2*_t))
MOT = sp.Lambda(_t, (1 - _t - sp.sqrt(1 - 2*_t - 3*_t**2)) / (2*_t**2))
E = {}
for f in glob.glob("../crawl/raw_*.json"): E.update(json.load(open(f)))
done = set(re.findall(r"A\d{6}", open("../REPORT.md").read()))
for d in glob.glob("../*/"): done |= set(re.findall(r"A\d{6}", d))

def gf_exprs(e):
    for l in e.get("formula") or []:
        if re.search(r"onjectur|e\.g\.f|E\.g\.f|Sum|Product|exp|log|hypergeom|\[", l): continue
        m = re.match(r"\s*(?:O\.)?[Gg]\.f\.?:?\s*(?:A\(x\)\s*=\s*)?(.*?)\s*(?:\.\s*-\s*_.*|\.?\s*$|;.*|, where.*)", l)
        if not m: continue
        t = m.group(1).strip().rstrip(".")
        t = re.sub(r"\s+(where|with)\s.*$", "", t).replace("[", "(").replace("]", ")")
        if not re.fullmatch(r"[xzcM0-9\+\-\*/\^\(\)\s\.sqrt]+", t) or not re.search("[xz]", t): continue
        try:
            ex = parse_expr(t.replace("^", "**"), local_dict={"x": x, "z": x, "c": CAT, "M": MOT, "sqrt": sp.sqrt}, transformations=TR)
        except Exception: continue
        if not ex.has(x) or ex.has(sp.Function): continue
        yield ex, l

def algebraic_eq(ex):
    rads = sorted({p for p in ex.atoms(sp.Pow) if isinstance(p.exp, sp.Rational) and p.exp.q > 1}, key=sp.count_ops)
    bases = {}
    for p in rads: bases.setdefault(p.base, set()).add(p.exp.q)
    sub, rels = {}, []
    for i, (b, qs) in enumerate(bases.items()):
        q = sp.ilcm(*qs, 1); r = sp.Symbol("r%d" % i)
        rels.append((r, r**q - b))
        for p in rads:
            if p.base == b: sub[p] = r**int(p.exp * q)
    P = sp.numer(sp.together(Y - ex.xreplace(sub)))
    for r, rel in rels: P = sp.resultant(sp.expand(P), sp.expand(rel), r)
    return sp.expand(P)

# Exact choice of the factor. A(x) is a root of P = prod of irreducible factors, so it is a root of at least one;
# a factor G with G(x, A) != 0 mod x^k, for the k known terms of A (the data, computed from the definition), is
# excluded exactly. The factor is accepted only if every other factor is excluded in this way.
CERT = {}
def first_nonzero(P, d, off, N):
    A = sum(sp.Integer(v) * x**(k + off) for k, v in enumerate(d[:N]))
    r = sp.expand(P.subs(Y, A))
    return next((k for k in range(N) if r.coeff(x, k) != 0), None)
def select_factor(facs, d, off, name, N=None):
    N = min(len(d), 20) if N is None else N
    ks = [first_nonzero(f, d, off, N) for f in facs]
    keep = [f for f, k in zip(facs, ks) if k is None]
    CERT[name] = dict(N=N, nfactors=len(facs), excluded_at=[k for k in ks if k is not None], unique=len(keep) == 1)
    return keep[0] if len(keep) == 1 else None
def dump_cert(fn):
    old = json.load(open(fn)) if glob.glob(fn) else {}
    old.update(CERT); json.dump(old, open(fn, "w"), indent=1)

def series_ok(P, d, off, N):
    A = sum(sp.Integer(v) * x**(k + off) for k, v in enumerate(d[:N]))
    r = sp.expand(P.subs(Y, A))
    return all(r.coeff(x, k) == 0 for k in range(N))

targets = [A for A, e in sorted(E.items()) if A not in done and any("onjectur" in l and "a(n-1)" in l for l in e.get("formula") or [])
           and not re.search(r"[Vv]erified|[Pp]roved|[Pp]roof|is true|confirmed|follows|straightforward to prove", " ".join((e.get("formula") or []) + (e.get("comment") or [])))]
res = {}
def handle(A):
    e = E[A]
    try: d = [int(v) for v in e["data"].split(",")]
    except Exception: return
    off = int(e["offset"].split(",")[0])
    recs = [l for l in e["formula"] if "onjectur" in l and "a(n-1)" in l]
    for ex, gl in gf_exprs(e):
        try:
            P = algebraic_eq(ex)
            facs = [f for f, _ in sp.factor_list(P, x, Y)[1] if sp.degree(f, Y) > 0]
            fac = select_factor(facs, d, off, A)
        except TO: raise
        except Exception: continue
        if fac is None: continue
        out = []
        for rl in recs:
            try:
                terms = parse_rec(rl.replace("^", "**"))
            except Exception: out.append(("analyse impossible", "", rl[:80])); continue
            if not terms: continue
            n0 = max(terms)
            r = prove(fac, terms, d, n0 + off)
            m_ = re.search(r"(?:n >= |degré )(-?\d+)", r)
            npr = (int(m_.group(1)) if "n >=" in r else int(m_.group(1)) + 1) if m_ and not r.startswith("L(A) non") else None
            if npr is not None and npr < off + n0: npr = off + n0
            bad = [m for m in range(off + n0, off + len(d)) if sum(terms[k].subs(n, m) * d[m - off - k] for k in terms) != 0]
            out.append((r, npr, bad, rl[:110]))
        res[A] = dict(gf=gl[:160], P=str(fac)[:300], offset=off, out=out)
        print(A, "|", gl[:60], "|", [(o[1], o[2][:5]) for o in out], flush=True)
        return

if __name__ == "__main__":
  for A in targets:
      signal.alarm(120)
      try: handle(A)
      except TO: print(A, "| délai dépassé", flush=True)
      finally: signal.alarm(0)
  json.dump(res, open("results.json", "w"), indent=1, ensure_ascii=False)
  dump_cert("factor_cert.json")
  ok = [A for A, v in res.items() if v["out"] and all(o[1] is not None and all(m < o[1] for m in o[2]) for o in v["out"])]
  print(len(targets), "cibles ;", len(res), "avec g.f. algébrique exploitable ;", len(ok), "prouvées :", " ".join(ok))
