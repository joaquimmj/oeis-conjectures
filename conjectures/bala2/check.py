# A001008 (Bala) : H(n) = (1/m) Sum_{k=1..n} (-1)^(k+1)/k * C(mk,k) * C(n+(m-1)k, n-k) pour tout m != 0 ;
# A056789 (Bala) : a(p^n) = 1 + (p-1) p^2 (p^(3n)-1) / (2 (p^3-1)).
from fractions import Fraction as F
from math import gcd
import sympy as sp
def gbin(a, k):           # coefficient binomial généralisé C(a, k), a rationnel
    r = F(1)
    for i in range(k): r = r * (a - i) / (i + 1)
    return r
H = lambda n: sum(F(1, k) for k in range(1, n + 1))
for m in [F(1), F(2), F(3), F(-1), F(-2), F(5, 2), F(-7, 3), F(1, 2)]:
    for n in range(1, 16):
        rhs = sum(F((-1)**(k + 1), k) * gbin(m * k, k) * gbin(n + (m - 1) * k, n - k) for k in range(1, n + 1)) / m
        assert rhs == H(n), (m, n)
# identité de Lagrange utilisée : Sum_k C(mk,k) y^k / k = m log B_m(y), B = 1 + y B^m ; contrôle symbolique pour m = 3
y = sp.Symbol("y")
B = 1
for _ in range(12): B = sp.expand(sp.series(1 + y * B**3, y, 0, 10).removeO())
lhs = sum(sp.binomial(3 * k, k) * y**k / k for k in range(1, 10))
assert sp.expand(sp.series(3 * sp.log(B), y, 0, 10).removeO() - lhs) == 0
def a056789(n): return sum(k * n // gcd(k, n)**2 for k in range(1, n + 1))
for p in (2, 3, 5, 7, 11):
    for e in range(1, 5 if p < 7 else 3):
        assert a056789(p**e) == 1 + (p - 1) * p**2 * (p**(3 * e) - 1) // (2 * (p**3 - 1))
print("OK")
