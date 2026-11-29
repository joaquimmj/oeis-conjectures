# A122399 : a(n) = Sum_k k^n k! S(n,k). Conjecture (Bala) : a(n) mod p purement périodique de période p-1 (n >= 1).
from sympy.functions.combinatorial.numbers import stirling
from math import factorial
from sympy import primerange
N = 120
a = [sum(k**n * factorial(k) * stirling(n, k) for k in range(n + 1)) for n in range(N + 1)]
for p in primerange(2, 40):
    assert all(a[n] % p == a[n + p - 1] % p for n in range(1, N + 1 - (p - 1))), p
    # forme fermée du lemme : a(n) == Sum_{k<p} Sum_j (-1)^(k-j) C(k,j) (kj)^n (mod p)
    from math import comb
    assert all(a[n] % p == sum((-1)**(k - j) * comb(k, j) * pow(k * j, n, p) for k in range(min(p, n + 1)) for j in range(k + 1)) % p for n in range(1, 60))
print("OK : périodicité p-1 (p < 40, n <= 120) et formule du lemme")
# A338040 : e.g.f. Sum_j 4^j (exp(jx)-1)^j, d'où a(n) = Sum_j 4^j j! S(n,j) j^n ; même lemme.
import re
txt = open("../phase0/A338040.txt").read()
data = [int(x) for x in re.findall(r"-?\d+", "".join(l[11:] for l in txt.split("\n") if l[:2] in ("%S", "%T", "%U")))]
b = [sum(4**j * factorial(j) * stirling(n, j) * j**n for j in range(n + 1)) for n in range(N + 1)]
assert b[:len(data)] == data
for p in primerange(2, 40):
    assert all(b[n] % p == b[n + p - 1] % p for n in range(1, N + 1 - (p - 1))), p
print("OK A338040 : données et périodicité p-1")
