# A001008 et A056789 : deux conjectures de P. Bala — vraies

## A001008 : H(n) = (1/m)·Σ_{k=1}^{n} ((−1)^{k+1}/k)·C(mk, k)·C(n + (m−1)k, n − k), pour tout m ≠ 0
1. **F.g. en n.** Comme C(n + (m−1)k, n − k) = C((n−k) + mk, n−k), on a
   Σ_{n≥k} C(n + (m−1)k, n−k)·xⁿ = x^k/(1−x)^{mk+1}. Le membre de droite a donc pour f.g.
   (1/(m(1−x)))·Σ_k ((−1)^{k+1}/k)·C(mk, k)·y^k, avec y = x/(1−x)^m.
2. **Lagrange.** Soit B = B_m(y) la série solution de B = 1 + y·B^m, et t = B − 1. On a
   [y^k] log B = (1/k)·[t^{k−1}] (1+t)^{mk−1} = C(mk−1, k−1)/k = C(mk, k)/(mk), d'où
   Σ_k C(mk, k)·y^k/k = m·log B_m(y). Ces identités sont polynomiales en m, donc valables pour tout m ≠ 0.
3. **Évaluation.** Le membre de droite a donc pour f.g. −log B_m(−x/(1−x)^m)/(1−x). Or B = 1 − x vérifie
   1 + (−x/(1−x)^m)·(1−x)^m = 1 − x, et B(0) = 1 : c'est la bonne racine. On obtient −log(1−x)/(1−x) = Σ H(n)xⁿ. ∎

## A056789 : a(pⁿ) = 1 + (p−1)p²(p^{3n} − 1)/(2(p³ − 1))
a(N) = Σ_{k≤N} lcm(k, N)/gcd(k, N) = Σ_k kN/gcd(k, N)². Pour N = pⁿ, on écrit k = p^i·j, où i est fixé et j ≤ p^f
est premier à p, avec f = n − i. Ce groupe contribue p^f·Σ_{j≤p^f, p∤j} j = p^f·p^{2f}(p−1)/(2p) pour f ≥ 1 ; le
terme k = pⁿ vaut 1. D'où a(pⁿ) = 1 + ((p−1)/(2p))·Σ_{f=1}^{n} p^{3f}, ce qui est la formule annoncée. ∎

## Contrôle
`check.py` vérifie :
- A001008 en arithmétique exacte pour n ≤ 15 et m ∈ {1, 2, 3, −1, −2, 5/2, −7/3, 1/2} ;
- l'identité de Lagrange (m = 3) ;
- A056789 pour p ≤ 11 et les petits n.

## A076552 : a(n) = −(1/3)·(−4)ⁿ·E_{2n}(−1/2) (Bala 2016) — vraie
On pose N = 2n+1. Comme B_N(x) = Σ_k C(N,k)·B_k·x^{N−k}, on a Σ_k C(N,k)·B_k·4^k = 4^N·B_N(1/4). Les termes
d'indice impair sont nuls, sauf k = 1 (B₁ = −1/2), qui vaut −2N. D'où a(n) = (−1)^{n+1}/(3N)·(4^N·B_N(1/4) + 2N).

On utilise trois identités classiques :
- E_m(x) = (2/(m+1))·(B_{m+1}(x) − 2^{m+1}·B_{m+1}(x/2)) ;
- B_N(−x) = (−1)^N·(B_N(x) + N·x^{N−1}) ;
- B_N(1/2) = 0 pour N impair.

Elles donnent E_{2n}(−1/2) = (2/N)·(2^N·B_N(1/4) + N·2^{1−N}), puis
−(1/3)·(−4)ⁿ·E_{2n}(−1/2) = (−1)^{n+1}/(3N)·(4^N·B_N(1/4) + 2N) = a(n). ∎
Contrôle : `check_A076552.py`, symbolique, pour n < 30.
