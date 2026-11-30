# A076552 : a(n) = (-1)^(n+1)/(3(2n+1)) Sum_k 16^k B(2k) C(2n+1,2k) ; conjecture (Bala) : a(n) = -(1/3)(-4)^n E(2n, -1/2).
import sympy as sp
x = sp.Symbol("x")
for n in range(0, 30):
    N = 2 * n + 1
    a = sp.Rational((-1)**(n + 1), 3 * N) * sum(16**k * sp.bernoulli(2 * k) * sp.binomial(N, 2 * k) for k in range(n + 1))
    b = -sp.Rational(1, 3) * (-4)**n * sp.euler(2 * n, sp.Rational(-1, 2))
    assert sp.simplify(a - b) == 0, n
    assert sp.simplify(a - sp.Rational((-1)**(n + 1), 3 * N) * (4**N * sp.bernoulli(N, sp.Rational(1, 4)) + 2 * N)) == 0
print("OK (n < 30)")
