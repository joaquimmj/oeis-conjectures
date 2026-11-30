# séries formelles tronquées à N termes (listes de Fraction)
from fractions import Fraction as F
def mul(a, b, N):
    c = [F(0)]*N
    for i, u in enumerate(a[:N]):
        if u:
            for j, v in enumerate(b[:N - i]): c[i+j] += u*v
    return c
def inv(a, N):
    a = list(a) + [F(0)]*N; b = [F(0)]*N; b[0] = 1/F(a[0])
    for n in range(1, N): b[n] = -sum(a[k]*b[n-k] for k in range(1, n+1)) / a[0]
    return b
def exp0(a, N):  # exp d'une série sans terme constant : n e_n = Σ k a_k e_{n-k}
    a = list(a) + [F(0)]*N; e = [F(0)]*N; e[0] = F(1)
    for n in range(1, N): e[n] = sum(k*a[k]*e[n-k] for k in range(1, n+1)) / n
    return e
def sqrt1(a, N):  # racine d'une série de terme constant 1
    a = list(a) + [F(0)]*N; r = [F(0)]*N; r[0] = F(1)
    for n in range(1, N): r[n] = (a[n] - sum(r[k]*r[n-k] for k in range(1, n))) / 2
    return r
def P(d, N):     # polynôme {degré: coeff} -> série
    v = [F(0)]*N
    for k, c in d.items():
        if k < N: v[k] += c
    return v
