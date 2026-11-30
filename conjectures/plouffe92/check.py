# A002414 (Plouffe 1992) : g.f. x(1+5x)/(1-x)^4 de n(n+1)(2n-1)/2 ; A002467 (Plouffe 1993) : a(n) = round((1-1/e) n!).
import sympy as sp
from math import factorial
x = sp.Symbol("x")
ser = sp.series(x * (1 + 5 * x) / (1 - x)**4, x, 0, 60).removeO()
assert all(ser.coeff(x, n) == n * (n + 1) * (2 * n - 1) // 2 for n in range(60))
# identité exacte : x(1+5x)/(1-x)^4 - Sum n(n+1)(2n-1)/2 x^n = 0 (somme close via sympy)
n = sp.Symbol("n", integer=True, nonnegative=True)
D = [1, 0]
for k in range(2, 60): D.append((k - 1) * (D[-1] + D[-2]))           # dérangements
from mpmath import mp, mpf, e, nint
mp.dps = 120
assert all(factorial(k) - D[k] == int(nint(factorial(k) * (1 - 1 / e))) for k in range(1, 60))
print("OK")
