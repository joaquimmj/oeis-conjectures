# A103885 : a(n) = [x^(2n)] ((1+x)/(1-x))^n ; conjecture (Bala) : a(n) = -[x^n] G(x)^(-n) (n >= 1), G = 1 + x(G^3 + G^4).
# Côté gauche (résidus) : A = Tr(g) - g(v), g(w) = (1-w^2)/(2(1-w-w^2)), v racine de v^3 - v^2 + z v + z (la grande).
# Côté droit (Lagrange, H = 1/G) : R = 2 - 1/(1 - z H'(w)), w = z/u, u = G(w) : z u^3 + z u^2 - u + 1 = 0.
# On vérifie que l'opérateur L de la récurrence n(2n-1)(5n^2-15n+11)a(n) = 2(55n^4-...)a(n-1) + (n-2)(2n-3)(5n^2-5n+1)a(n-2)
# annule A et R (réduction exacte), puis A(0) = R(0) = 1.
import sympy as sp
from sympy import QQ, Poly
z, v, u, n, W = sp.symbols("z v u n W")
K = QQ.frac_field(z)
def field(Cexpr, t):
    CP = Poly(Cexpr, t, domain=K)
    dt = (Poly(-sp.diff(Cexpr, z), t, domain=K) * Poly(sp.diff(Cexpr, t), t, domain=K).invert(CP)).rem(CP)
    def el(e):
        num, den = sp.fraction(sp.together(e))
        return (Poly(num, t, domain=K) * Poly(den, t, domain=K).invert(CP)).rem(CP)
    def deriv(F):
        out = Poly(0, t, domain=K)
        for (j,), c in F.terms():
            cc = K.to_sympy(c)
            out += Poly(sp.diff(cc, z) * t**j, t, domain=K)
            if j: out += Poly(cc * j * t**(j - 1), t, domain=K) * dt
        return out.rem(CP)
    return CP, el, deriv
def apply_L(F, CP, deriv, t):
    p0 = n * (2*n - 1) * (5*n**2 - 15*n + 11)
    p1 = -2 * (55*n**4 - 220*n**3 + 296*n**2 - 152*n + 24)
    p2 = -(n - 2) * (2*n - 3) * (5*n**2 - 5*n + 1)
    T = [F]
    for _ in range(4): T.append((Poly(z, t, domain=K) * deriv(T[-1])).rem(CP))
    L = Poly(0, t, domain=K)
    for i, p in enumerate((p0, p1, p2)):
        q = Poly(sp.expand(p.subs(n, n + i)), n)
        for k in range(q.degree() + 1):
            L += Poly(z**i * q.coeff_monomial(n**k), t, domain=K) * T[k]
    return L.rem(CP)
# côté gauche
C1 = v**3 - v**2 + z*v + z
CP1, el1, der1 = field(C1, v)
g = lambda w: (1 - w**2) / (2 * (1 - w - w**2))
gv = el1(g(v))
# trace : Tr(v^k) par Newton (e1 = 1, e2 = z, e3 = -z)
e1, e2, e3 = 1, z, -z
pk = [3, e1, e1 * e1 - 2 * e2]
for k in range(3, 10): pk.append(sp.expand(e1 * pk[-1] - e2 * pk[-2] + e3 * pk[-3]))
tr = sum(K.to_sympy(c) * pk[j] for (j,), c in gv.terms())
A = (Poly(sp.together(tr), v, domain=K) - gv).rem(CP1)
LA = apply_L(A, CP1, der1, v)
print("L(A) =", LA.as_expr())
# côté droit
C2 = z*u**3 + z*u**2 - u + 1
CP2, el2, der2 = field(C2, u)
w = z / u
P = u - 1 - W * (u**3 + u**4)                  # G(W) = u
Gp = (-sp.diff(P, W) / sp.diff(P, u)).subs(W, w)
Hp = -Gp / u**2                                 # H = 1/G
R = el2(2 - 1 / (1 - z * Hp))
LR = apply_L(R, CP2, der2, u)
print("L(R) =", LR.as_expr())
# contrôle direct par séries tronquées exactes : -[x^n] G^(-n) == [x^(2n)] ((1+x)/(1-x))^n, 1 <= n < 25
from fractions import Fraction as Fr
from math import comb
N = 26
mul = lambda a, b: [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(N)]
Gs = [Fr(1)] + [Fr(0)] * (N - 1)
for _ in range(N):
    G3 = mul(mul(Gs, Gs), Gs); G4 = mul(G3, Gs)
    Gs = [Fr(1) if k == 0 else G3[k - 1] + G4[k - 1] for k in range(N)]
Hs = [Fr(1)] + [Fr(0)] * (N - 1)            # H = 1/G
for k in range(1, N): Hs[k] = -sum(Gs[j] * Hs[k - j] for j in range(1, k + 1))
a = lambda m: sum(2**i * comb(m, i) * comb(2*m - 1, i - 1) for i in range(1, m + 1))
pw, ok = [Fr(1)] + [Fr(0)] * (N - 1), True
for m in range(1, N - 1):
    pw = mul(pw, Hs); ok &= (-pw[m] == a(m))
print("contrôle séries n < 25 :", ok)
