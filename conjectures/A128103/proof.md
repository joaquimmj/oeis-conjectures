# A128103 : conjecture de P. Bala (2020) — vraie

**Énoncé.** a(n) = nombre de permutations de [n] ayant un nombre pair de montées
= Σ_{k=0}^{n} Σ_{j=0}^{k} (−1)^{n+j}·C(n, k−j)·jⁿ.

## Preuve
On note F(n) la double somme. Comme Σ_{k=j}^{n} C(n, k−j) = c_{n−j} avec c_m = Σ_{i≤m} C(n, i), et
jⁿ = Σ_l l!·S(n,l)·C(j,l), on a F(n) = Σ_l l!·S(n,l)·T(n,l), où T(n,l) = Σ_j (−1)^{n+j}·C(j,l)·c_{n−j}.

**Lemme.** T(n,l) = (−2)^{n−l}/2 pour l < n, et T(n,n) = 1.
*Preuve.* On utilise Σ_j C(j,l)(−u)^j = (−u)^l/(1+u)^{l+1} et Σ_m c_m u^m = (1+u)ⁿ/(1−u). Par convolution,
T(n,l) = (−1)^{n+l}·[u^N] (1+u)^{N−1}/(1−u), avec N = n − l. Pour N ≥ 1, ce coefficient vaut
Σ_i C(N−1, i) = 2^{N−1} ; pour N = 0, il vaut 1. ∎

D'où F(n) = n! + (1/2)·Σ_{l<n} l!·S(n,l)·(−2)^{n−l} = (n! + A_n(−1))/2, par la formule de Frobenius
A_n(t) = Σ_l l!·S(n,l)·(t−1)^{n−l} pour le polynôme eulérien. Or (A_n(1) + A_n(−1))/2 est le nombre de permutations
ayant un nombre pair de descentes, égal à celui des permutations ayant un nombre pair de montées (passage au
complément). Pour n = 0, F(0) = 1 = a(0). ∎

## Contrôle
`check.py` vérifie la formule par énumération pour n ≤ 8, et le lemme pour n < 25.
