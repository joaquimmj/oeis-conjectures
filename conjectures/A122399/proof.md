# A122399, A338040 : conjectures de P. Bala (2022) — vraies

**Énoncé** (identique dans les deux entrées). Pour p premier, la suite (a(n) mod p), n ≥ 1, est purement
périodique de période p − 1.

**Forme commune.** a(n) = Σ_k c^k·k!·S(n,k)·kⁿ, avec c = 1 pour A122399 et c = 4 pour A338040. Pour A338040,
l'e.g.f. Σ_j 4^j(e^{jx} − 1)^j et l'identité (e^y − 1)^j = j!·Σ_n S(n,j)·yⁿ/n!, prise en y = jx, donnent cette
forme.

**Preuve.**
- k! ≡ 0 (mod p) pour k ≥ p.
- k!·S(n,k) = Σ_{i=0}^{k} (−1)^{k−i}·C(k,i)·iⁿ.
- D'où a(n) ≡ Σ_{k<p} Σ_{i≤k} c^k·(−1)^{k−i}·C(k,i)·(ki)ⁿ (mod p).

Par le petit théorème de Fermat, chaque (ki)ⁿ mod p est périodique de période divisant p − 1 pour n ≥ 1 ; il est
nul pour tout n ≥ 1 si p | ki. La somme finie l'est donc aussi. ∎

**Contrôle :** `check.py` vérifie la périodicité exacte pour p < 40 et n ≤ 120, la formule du lemme, et les
données de A338040. Apport modeste.
