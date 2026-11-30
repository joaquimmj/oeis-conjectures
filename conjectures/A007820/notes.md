# A007820 (Bala 2025) : (2n+1)² | S(2(2n+1), 2n+1) — prouvée pour 2n+1 premier, vérifiée jusqu'à 601 (non comptée)

On note m = 2n+1 et S(2m, m) = h_m(1, …, m), le polynôme symétrique complet de degré m.

**Réduction (pour tout m impair).** On apparie i et m−i pour i ≤ k = (m−1)/2 :
Π_{i≤m} 1/(1 − it) = (1/(1 − mt))·Π_i 1/(1 − mt + c_i t²), avec c_i = i(m−i). En développant au premier ordre en m,
et comme Π_i 1/(1 + c_i t²) est paire, on obtient

  h_m(1, …, m) ≡ m·X (mod m²),  X = [s^k] (1/E(s))·(1 + Σ_i 1/(1 + c_i s)),  E(s) = Π_i (1 + c_i s).

La conjecture équivaut donc à X ≡ 0 (mod m). La réduction et X ≡ 0 sont vérifiés pour m impair ≤ 301
(`reduction.py`), et la conjecture pour m ≤ 601 (`scan.py`, `scan.out`).

**Cas m = p premier : prouvé.** Modulo p, on a c_i ≡ −i², et les −c_i ≡ i² (i ≤ k) parcourent une fois chaque
résidu quadratique. Ces résidus sont les racines de x^k − 1, d'où :
- E(s) ≡ 1 − s^k ;
- Σ_r 1/(1 − rs) ≡ k/(1 − s^k), car Σ_r r^j ≡ k si k | j, et 0 sinon.

Donc X ≡ [s^k] (1 + s^k)(1 + k + k s^k) = 1 + 2k = p ≡ 0 (mod p), et p² | S(2p, p).

**Cas composé : ouvert ici.** Les i² mod m ne forment plus un groupe. Il faudrait traiter chaque p^e ∥ m modulo
p^{2e}. Non comptée.
