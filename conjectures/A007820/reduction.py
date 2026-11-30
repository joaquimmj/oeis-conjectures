# A007820 : réduction de proof.md. h_m(1..m) == m * X (mod m^2), X = [s^k] (1/E)(1 + Sum_i 1/(1 + c_i s)),
# E = Prod_{i<=k} (1 + c_i s), c_i = i(m-i), k = (m-1)/2 ; vérification de la réduction et de X == 0 (mod m), m impair <= 301.
from sympy.functions.combinatorial.numbers import stirling
from sympy import isprime
def series_inv_prod(cs, K, mod):
    # coefficients de Prod 1/(1 + c s) jusqu'à s^K, modulo mod
    out = [1] + [0] * K
    for c in cs:
        for j in range(1, K + 1): out[j] = (out[j] - c * out[j - 1]) % mod
    return out
bad = []
for m in range(3, 302, 2):
    k = (m - 1) // 2
    cs = [i * (m - i) for i in range(1, k + 1)]
    M2 = m * m
    invE = series_inv_prod(cs, k, M2)
    X = invE[k]
    for c in cs:
        extra = series_inv_prod(cs + [c], k, M2)
        X = (X + extra[k]) % M2
    h = stirling(2 * m, m) % M2
    assert h == (m * X) % M2, m             # réduction de l'étape 1
    if X % m: bad.append(m)
print("réduction vérifiée pour m impair <= 301 ; X non divisible par m :", bad)
# identité clé de proof.md : X = m * [s^k] 1/E  (exacte, sur Z), vérifiée sans réduction modulaire
for m in range(3, 202, 2):
    k = (m - 1) // 2
    cs = [i * (m - i) for i in range(1, k + 1)]
    big = 10**200
    bk = series_inv_prod(cs, k, big)[k]
    X = bk + sum(series_inv_prod(cs + [c], k, big)[k] for c in cs)
    assert X % big == (m * bk) % big, m
print("X = m * b_k vérifié exactement pour m impair <= 201")
