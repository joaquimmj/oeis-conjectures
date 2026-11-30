# Récurrences conjecturées pour des suites à e.g.f. f = Σ_i R_i(x)·exp(H_i(x)) (+ éventuellement R·T, T' algébrique),
# avec R_i, H_i dans ℚ(x)[s]/(s² − Δ). Avec b(n) = a(n)/n! et r l'ordre :
#   Σ p_k(n) a(n−k) = (n−r)!·Σ q_k(n) b(n−k),  q_k(n) = p_k(n)·Π_{j=k}^{r−1}(n−j)  (n ≥ r).
# On calcule L(f), L = Σ x^k q_k(θ+k), terme à terme et exactement : (R e^H)' = (R' + R H') e^H.
# Les exp(H_i), H_i distincts non constants entre eux, sont linéairement indépendants sur les fonctions
# algébriques ; L(f) est donc un polynôme ssi la partie en exp(0) est un polynôme et les autres parties sont nulles.
import json, signal
import sympy as sp
from prove_all import E, parse_rec, n, TO
import sys; sys.path.insert(0, '../bala3')
from ps import mul
x, s = sp.symbols("x s")

from sympy import QQ, Poly
K = QQ.frac_field(x)
class Alg:
    # éléments : Poly en s sur ℚ(x), réduits modulo s² − Δ ; θ et d/dx exacts, sans simplification symbolique
    def __init__(self, D):
        self.D = sp.sympify(D); self.M = Poly(s**2 - self.D, s, domain=K)
        self.ds = Poly(sp.diff(self.D, x) / (2*self.D) * s, s, domain=K)      # s' = Δ' s / (2Δ)
    def P(self, e): return Poly(self.norm(e), s, domain=K)
    def dP(self, p):
        out = Poly(0, s, domain=K)
        for (j,), c in p.terms():
            cc = K.to_sympy(c)
            out += Poly(sp.diff(cc, x) * s**j, s, domain=K)
            if j: out += Poly(cc * j * s**(j - 1), s, domain=K) * self.ds
        return out.rem(self.M)
    def norm(self, e):
        num, den = sp.fraction(sp.together(sp.sympify(e)))
        dp = sp.Poly(sp.expand(den), s); dp = sp.Poly(sp.rem(dp.as_expr(), s**2 - self.D, s), s)
        a, b = (dp.coeff_monomial(1), dp.coeff_monomial(s))
        num = sp.expand(num * (a - b*s)); den = sp.expand(a**2 - b**2*self.D)
        num = sp.rem(num, s**2 - self.D, s)
        c0, c1 = sp.Poly(num, s).coeff_monomial(1), sp.Poly(num, s).coeff_monomial(s)
        return sp.cancel(c0/den) + sp.cancel(c1/den)*s
    def d(self, e): return self.norm(sp.diff(e, x) + sp.diff(e, s)*sp.diff(self.D, x)/(2*s))

def apply_L(terms, parts, alg, tau=None):
    X = Poly(x, s, domain=K)
    parts = {k: alg.P(v) for k, v in parts.items()}
    Hs = {k: alg.dP(alg.P(k[1] if isinstance(k, tuple) else k)) for k in parts}
    tauP = alg.P(tau) if tau is not None else None
    # parts : {H: R} pour Σ R e^H ; avec tau : clé ("T", H) pour R·T·e^H (ici seulement H = 0)
    r = max(terms); out = {}
    for k, p in terms.items():
        q = sp.Poly(sp.expand((p * sp.prod([n - j for j in range(k, r)])).subs(n, n + k)), n)
        for key, R in parts.items():
            cur = {key: R}
            for c in reversed(q.all_coeffs()):
                cP = Poly(x**k * c, s, domain=K)
                for kk, v in cur.items(): out[kk] = out.get(kk, Poly(0, s, domain=K)) + cP * v
                nxt = {}
                for kk, v in cur.items():
                    nv = (X * (alg.dP(v) + (v * Hs[kk]).rem(alg.M))).rem(alg.M)
                    nxt[kk] = nxt.get(kk, Poly(0, s, domain=K)) + nv
                    if isinstance(kk, tuple):
                        Hs.setdefault(0, Poly(0, s, domain=K))
                        nxt[0] = nxt.get(0, Poly(0, s, domain=K)) + (X * v * tauP).rem(alg.M)
                cur = nxt
    return {kk: sp.cancel(v.as_expr()) for kk, v in out.items()}

from fastser import ser as fser
def data_series(parts, alg, N, tauT=None):
    if tauT is None:   # développement exact rapide (Fractions) ; division par x tolérée : on développe x^2·f puis on décale
        tot = [0] * (N + 2)
        for H, R in parts.items():
            Hx = sp.cancel(sp.together(H)); 
            c = fser(sp.expand(x**2 * R), N + 2 + 6, x, s, alg.D)[:N + 2]
            c = mul(c, fser(sp.exp(Hx), N + 2 + 6, x, s, alg.D)[:N + 2], N + 2) if Hx != 0 else c
            tot = [u + v for u, v in zip(tot, c)]
        assert tot[0] == tot[1] == 0
        return [tot[m + 2] * sp.factorial(m) for m in range(N)]
    sub = {s: sp.sqrt(alg.D)}
    f = sum(R.subs(sub) * sp.exp(H.subs(sub) if not isinstance(H, tuple) else 0) * (tauT if isinstance(H, tuple) else 1)
            for H, R in parts.items())
    ser = sp.series(f, x, 0, N).removeO()
    return [sp.simplify(ser.coeff(x, m) * sp.factorial(m)) for m in range(N)]

S = s
CASES = {   # e.g.f. de l'entrée réécrite en Σ R e^H ; Δ ; (T, τ = T') éventuel
 "A000704": (1, {x + x**2/2: sp.Rational(1, 2), x - x**2/2: sp.Rational(1, 2)}, None),
 "A000986": (1 - x, {-x - x**2/4 + x/(2*(1 - x)): 1/S}, None),
 "A002627": (1, {x: 1/(1 - x), 0: -1/(1 - x)}, None),
 "A010845": (1, {x: 1/(1 - 3*x)}, None),
 "A080894": (1 - 2*x - 3*x**2, {(1 - x - S)/(2*x): 1}, None),
 "A227918": (1, {x: 1/(1 - x), -x: 4/(1 - x), 0: -4/(1 - x) - 1 + 2*x}, None),
 "A272261": (1 - 4*x, {-1 + S: 1/S}, None),
 "A278992": (1 - 2*x, {-1 - x + S: (1 + S)/S, -x: -(2 - x)}, None),
 "A111942": (1 - x**2/4, {("T", 0): (1 - x/2)/S}, (sp.acos(1 - x**2/2), 1/S)),   # T = arccos(1 − x²/2) = 2 arcsin(x/2), T' = 1/√(1 − x²/4)
}
if __name__ == "__main__":
    res = {}
    for A, (D, parts, T) in CASES.items():
        signal.alarm(900)
        try:
            alg = Alg(D)
            parts = {(k if isinstance(k, tuple) else alg.norm(k)): alg.norm(v) for k, v in parts.items()}
            e = E[A]; d = [int(v) for v in e["data"].split(",")]; off = int(e["offset"].split(",")[0])
            rl = next(l for l in e["formula"] if "onjectur" in l and "a(n-1)" in l)
            terms = parse_rec(rl.replace("^", "**")); r = max(terms)
            N = min(len(d) + off, 16)
            okd = data_series(parts, alg, N, T[0] if T else None)[off:] == d[:N - off]
            out = apply_L(terms, parts, alg, T[1] if T else None)
            nonzero = {str(k): str(v)[:60] for k, v in out.items() if v != 0 and k != 0}
            P0 = out.get(0, 0)
            poly = P0 == 0 or (P0.is_polynomial(x) and not P0.has(s))
            D0 = sp.Poly(P0, x).degree() if poly and P0 != 0 else -1
            npr = max(D0 + 1, r + off) if (poly and not nonzero) else None
            bad = [m for m in range(off + r, off + len(d)) if sum(terms[k].subs(n, m) * d[m - off - k] for k in terms) != 0]
            res[A] = dict(data_ok=bool(okd), proved_from=npr, bad=bad, rest=nonzero, P0=str(P0)[:100], rec=rl[:110])
            print(A, "| e.g.f. = données", okd, "| autres parties nulles", not nonzero, "| partie exp(0) :", str(P0)[:40],
                  "| prouvée pour n >=", npr, "| échecs sur données", bad[:5], flush=True)
        except TO: print(A, "délai dépassé", flush=True)
        finally: signal.alarm(0)
    json.dump(res, open("egf_results.json", "w"), indent=1, ensure_ascii=False)
