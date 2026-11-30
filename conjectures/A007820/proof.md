# A007820 : conjecture de P. Bala (2025), (2n+1)² divise S(2(2n+1), 2n+1) — vraie

On note m = 2n+1, impair, k = (m−1)/2 et S(2m, m) = h_m(1, 2, …, m), le polynôme symétrique complet, coefficient de
t^m dans Π_{i=1}^{m} 1/(1 − it).

## Preuve
1. **Appariement.** On regroupe i et m − i pour i ≤ k, et on pose c_i = i(m−i) et A_i = 1 + c_i t². Alors
   Π_{i≤m} 1/(1 − it) = (1/(1 − mt))·Π_{i≤k} 1/(A_i − mt).
2. **Développement modulo m²**, coefficient par coefficient, avec des séries à coefficients entiers :
   - 1/(A_i − mt) ≡ 1/A_i + mt/A_i² ;
   - 1/(1 − mt) ≡ 1 + mt.

   D'où, avec E = Π_i A_i :

   Π_{i≤m} 1/(1 − it) ≡ (1/E)·(1 + mt + mt·Σ_i 1/A_i) (mod m²).
3. **Parité.** 1/E est une série paire en t et m est impair. Seule la partie mt·(…) contribue au coefficient de t^m,
   ce qui donne, avec s = t² :

   S(2m, m) ≡ m·X (mod m²),  X = [s^k] (1/E(s))·(1 + Σ_i 1/(1 + c_i s)).
4. **Identité clé.** On a 1 + Σ_i 1/(1 + c_i s) = (k+1) − s·E′/E. Donc
   (1/E)(…) = (k+1)/E + s·(1/E)′, et en prenant le coefficient de s^k :
   X = (k+1)·b_k + k·b_k = (2k+1)·b_k = m·b_k, avec b_k = [s^k] 1/E(s) ∈ ℤ.
5. **Conclusion.** S(2m, m) ≡ m²·b_k ≡ 0 (mod m²). ∎

## Contrôles
- `scan.py` (sortie `scan.out`) : m² | S(2m, m) pour m impair ≤ 601.
- `reduction.py` : la congruence de l'étape 3 pour m ≤ 301, et l'identité X = m·b_k exactement pour m ≤ 201.

## Remarque
Pour m premier, on retrouve aussi le résultat par les résidus quadratiques, inutiles ici. Le même argument donne
plus généralement m² | h_m(x₁, …, x_m) pour toute famille de m entiers dont les x_i et m − x_i s'apparient modulo m.
