# A007837 : partitions de [n] en blocs de tailles distinctes ; congruences de Gauss a(n p^k) == a(n p^(k-1)) (mod p^k).
from math import factorial
from sympy import primerange
N = 400
# e.g.f. Prod_k (1 + x^k/k!) : a(n) = Sum sur les partitions de n en parts distinctes de n!/Prod(k!)
cnt = [0] * (N + 1); cnt[0] = 1                     # polynômes en coefficients exacts : on travaille sur n!-multiplicateurs
from fractions import Fraction as F
c = [F(0)] * (N + 1); c[0] = F(1)
for k in range(1, N + 1):
    fk = F(1, factorial(k))
    for m in range(N, k - 1, -1): c[m] += c[m - k] * fk
a = [int(c[n] * factorial(n)) for n in range(N + 1)]
assert a[:10] == [1, 1, 1, 4, 5, 16, 82, 169, 541, 2272]
bad = []
for p in primerange(2, 50):
    q = p
    while q <= N:
        for n in range(1, N // q + 1):
            if (a[n * q] - a[n * q // p]) % q: bad.append((n, p, q))
        q *= p
print("échecs :", bad[:5], len(bad))
# A185895 : e.g.f. Prod (1 - x^k/k!) (version signée) ; congruences de Gauss (conjecture 3)
c = [F(0)] * (N + 1); c[0] = F(1)
for k in range(1, N + 1):
    fk = F(1, factorial(k))
    for m in range(N, k - 1, -1): c[m] -= c[m - k] * fk
b = [int(c[n] * factorial(n)) for n in range(N + 1)]
bad = []
for p in primerange(2, 50):
    q = p
    while q <= N:
        for n in range(1, N // q + 1):
            if (b[n * q] - b[n * q // p]) % q: bad.append((n, p, q))
        q *= p
print("A185895 échecs :", bad[:5], len(bad))
# A032312 : e.g.f. (Prod (1 + x^k/k!))^2 (deux couleurs, tailles distinctes dans chaque couleur) ; données et Gauss
import re
txt = open("../phase0/A032312.txt").read()
dat = [int(x) for x in re.findall(r"-?\d+", "".join(l[11:] for l in txt.split("\n") if l[:2] in ("%S", "%T", "%U")))]
e1 = [F(a[n], factorial(n)) for n in range(N + 1)]                 # e.g.f. de A007837
d = [int(sum(e1[i] * e1[n - i] for i in range(n + 1)) * factorial(n)) for n in range(N + 1)]
assert d[:len(dat)] == dat, (dat[:6], d[:6])
bad = [(n, q) for p in primerange(2, 50) for q in [p**e for e in range(1, 9) if p**e <= N] for n in range(1, N // q + 1) if (d[n * q] - d[n * q // p]) % q]
print("A032312 échecs :", bad[:5], len(bad))
