# A167638 : 1 + x^3 exp(Σ g(n,x) x^(2n)/n) = forme close de l'entrée ; séries exactes tronquées.
import json, glob
from math import comb
from ps import F, mul, exp0, sqrt1, inv, P
E = {}
for f in glob.glob('../crawl/raw_*.json'): E.update(json.load(open(f)))
data = [int(v) for v in E['A167638']['data'].split(',')]
N = 60
L = [F(0)]*N
for n in range(1, N // 2 + 1):
    g = P({0: 0}, N); y = P({0: 1}, N)
    for k in range(n + 1):
        g = [u + comb(n, k)**2 * v for u, v in zip(g, y)]
        y = mul(y, P({0: 1, 1: 1}, N), N)
    for i in range(N - 2*n): L[i + 2*n] += g[i] / n
A = P({0: 1}, N); e = exp0(L, N)
for i in range(N - 3): A[i + 3] += e[i]
# forme close (1 + 2x - x^3 - s)/(2x(1+x)), s = sqrt(1-4x^2-2x^3+x^6) : on divise le numérateur par 2x
s = sqrt1(P({0: 1, 2: -4, 3: -2, 6: 1}, N + 1), N + 1)
num = [a - b for a, b in zip(P({0: 1, 1: 2, 3: -1}, N + 1), s)]
assert num[0] == 0
closed = mul([c / 2 for c in num[1:]], inv(P({0: 1, 1: 1}, N), N), N)
assert A == closed and [int(v) for v in A][:len(data)] == data
# lemme de la preuve : G := Σ N_m(y) t^m vérifie G = t(1+G)(1+yG) et exp(Σ g_n(y) t^n/n) = G/t, ici en y = 2 et y = 3
for yv in (2, 3):
    G = [F(0)]*N
    for _ in range(N):   # point fixe G = t(1+G)(1+yG)
        G = [F(0)] + mul([F(1) + G[0]] + G[1:], [F(1) + yv*G[0]] + [yv*c for c in G[1:]], N)[:N-1]
    Lg = [F(0)] + [F(sum(comb(n, k)**2 * yv**k for k in range(n + 1)), n) for n in range(1, N)]
    assert exp0(Lg, N)[:N-1] == G[1:]
print("A167638 :", N, "termes OK ; lemme Narayana OK (y = 2, 3)")
