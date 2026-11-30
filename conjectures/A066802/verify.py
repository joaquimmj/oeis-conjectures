# A066802 : C(6n,3n) = [x^n] G(x)^(2n), conjecture de Bala, avec x G^2 - (1 - 5x - 5x^2 + x^3) G + (1+x)^4 = 0.
# Lagrange : Sum_n [x^n] F^n z^n = R = 1/(1 - z F'(w)), w = z F(w), F = G^2 ; ici w = z u^2 avec u = G(w).
# On vérifie L(R) = 0 dans Q(z)[u]/(Qz), L = p(theta) - z q(theta+1) étant l'opérateur de la récurrence de C(6n,3n).
import sympy as sp
from sympy import QQ, Poly
z, u, w, n = sp.symbols("z u w n")
P = w * u**2 - (1 - 5*w - 5*w**2 + w**3) * u + (1 + w)**4
K = QQ.frac_field(z)
Qz = sp.expand(P.subs(w, z * u**2))
QP = Poly(Qz, u, domain=K)
assert sp.degree(sp.gcd(Poly(Qz, u), Poly(sp.diff(Qz, u), u)).as_expr(), u) == 0
inv = lambda e: Poly(e, u, domain=K).invert(QP)
red = lambda e: Poly(e, u, domain=K).rem(QP)
du_dz = (Poly(-sp.diff(Qz, z), u, domain=K) * inv(sp.diff(Qz, u))).rem(QP)
dG_dw = (-sp.diff(P, w) / sp.diff(P, u)).subs(w, z * u**2)          # dG/dw en (w, u)
num, den = sp.fraction(sp.together(dG_dw))
Fp = (Poly(2 * u * num, u, domain=K) * inv(den)).rem(QP)             # F'(w) = 2 u G'(w)
R = inv((1 - Poly(z, u, domain=K) * Fp).as_expr())
def deriv(Fe):
    out = Poly(0, u, domain=K)
    for (j,), c in Fe.terms():
        cc = K.to_sympy(c)
        out += Poly(sp.diff(cc, z) * u**j, u, domain=K)
        if j: out += Poly(cc * j * u**(j - 1), u, domain=K) * du_dz
    return out.rem(QP)
theta = lambda Fe: (Poly(z, u, domain=K) * deriv(Fe)).rem(QP)
p = sp.expand((3*n - 2)**2 * (3*n - 1)**2 * (3*n)**2)
q = sp.expand(sp.prod([6*n - i for i in range(6)]))
pP, qP = Poly(p, n), Poly(sp.expand(q.subs(n, n + 1)), n)
T = [R]
for _ in range(6): T.append(theta(T[-1]))
L = Poly(0, u, domain=K)
for k in range(7):
    L += Poly(pP.coeff_monomial(n**k), u, domain=K) * T[k] - Poly(z * qP.coeff_monomial(n**k), u, domain=K) * T[k]
L = L.rem(QP)
print("L(R) == 0 :", L.is_zero)
# contrôle : séries tronquées (G depuis l'équation quadratique, G(0) = 1)
from fractions import Fraction as Fr
from math import comb
N = 40
mul = lambda a, b: [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(N)]
G = [Fr(0)] * N
G[0] = Fr(1)
c = [1, -5, -5, 1] + [0] * N; num4 = [1, 4, 6, 4, 1] + [0] * N
for it in range(N):   # G = ((1+x)^4 + x G^2) / (1 - 5x - 5x^2 + x^3), itération de point fixe
    G2 = mul(G, G); rhs = [num4[k] + (G2[k - 1] if k else 0) for k in range(N)]
    new = [Fr(0)] * N
    for k in range(N): new[k] = rhs[k] - sum(c[j] * new[k - j] for j in range(1, min(k, 3) + 1))
    G = new
assert [int(g) for g in G[:4]] == [1, 10, 81, 720]
pw = [Fr(1)] + [Fr(0)] * (N - 1); ok = True
for k in range(1, 18):
    pw = mul(pw, mul(G, G))
    ok &= pw[k] == comb(6 * k, 3 * k)
print("[x^n] G^(2n) = C(6n,3n), 1 <= n < 18 :", ok)
