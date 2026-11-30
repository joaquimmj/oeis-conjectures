# A128103 : a(n) = #permutations de [n] à nombre pair de montées ; formule de Bala et identité T(n,l) de proof.md.
from math import comb, factorial
from itertools import permutations
from fractions import Fraction as F
bala = lambda n: sum((-1)**(n + j) * comb(n, k - j) * j**n for k in range(n + 1) for j in range(k + 1))
for n in range(0, 9):
    cnt = sum(1 for p in permutations(range(n)) if sum(p[i] < p[i + 1] for i in range(n - 1)) % 2 == 0)
    assert cnt == bala(n), n
for n in range(1, 25):
    for l in range(n + 1):
        T = sum((-1)**(n + j) * comb(j, l) * sum(comb(n, i) for i in range(n - j + 1)) for j in range(l, n + 1))
        assert T == F((-2)**(n - l), 2) + (F(1, 2) if l == n else 0)
print("OK : formule (n <= 8 par énumération) et identité T (n < 25)")
