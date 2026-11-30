# Développement exact (Fraction) d'expressions sympy en x et s = √Δ, Δ(0) = 1 : +, ×, puissances entières, exp(H), H(0) = 0.
import sympy as sp, sys
sys.path.insert(0, "../bala3")
from ps import F, mul, inv, exp0, sqrt1
def ser(e, N, x, s, D):
    S = sqrt1(ser(sp.expand(D), N, x, s, None), N) if D is not None else None
    def go(e):
        if e.is_Number: return [F(int(e.p), int(e.q))] + [F(0)] * (N - 1)
        if e == x: return [F(0), F(1)] + [F(0)] * (N - 2)
        if e == s: return list(S)
        if e.is_Add:
            r = [F(0)] * N
            for a in e.args: r = [u + v for u, v in zip(r, go(a))]
            return r
        if e.is_Mul:   # facteur x^k (k < 0 permis) traité par décalage ; N + 4 termes de marge
            k = sum(int(a.exp) if a.is_Pow and a.base == x else (1 if a == x else 0) for a in e.args)
            r = [F(1)] + [F(0)] * (N - 1)
            for a in e.args:
                if a == x or (a.is_Pow and a.base == x): continue
                r = mul(r, go(a), N)
            if k >= 0: return ([F(0)] * k + r)[:N]
            assert all(c == 0 for c in r[:-k]), "pôle en 0"
            return r[-k:] + [F(0)] * (-k)    # shortcut: les -k derniers termes sont faux ; marge prise par l'appelant
        if e.is_Pow and e.exp.is_Integer:
            b = go(e.base); k = int(e.exp)
            if k < 0: b, k = inv(b, N), -k
            r = [F(1)] + [F(0)] * (N - 1)
            for _ in range(k): r = mul(r, b, N)
            return r
        if isinstance(e, sp.exp):
            h = go(e.args[0]); assert h[0] == 0, "H(0) != 0"
            return exp0(h, N)
        raise ValueError(e)
    return go(sp.sympify(e))
