# A007837 et A185895 (conjecture 3) : congruences de Gauss (P. Bala 2022) — vraies

**Énoncé.**
- a(n) = nombre de partitions de [n] en blocs de tailles deux à deux distinctes (A007837) ;
- version signée : b(n) = Σ (−1)^{nombre de blocs} sur ces mêmes partitions, d'e.g.f. Π_k (1 − x^k/k!) (A185895) ;
- dans les deux cas, a(n·p^k) ≡ a(n·p^{k−1}) (mod p^k) pour tout premier p et tous n, k ≥ 1.

## Preuve (action d'un p-groupe cyclique)
Soit X l'ensemble des partitions de [np^k] en blocs de tailles distinctes. Soit σ une permutation de [np^k] formée
de n cycles de longueur p^k ; le groupe G = ⟨σ⟩ ≅ C_{p^k} agit sur X.
1. **Orbites libres hors des points fixes de τ.** Soit τ = σ^{p^{k−1}}, qui engendre l'unique sous-groupe d'ordre p
   de G. Tout sous-groupe non trivial de G contient ⟨τ⟩. Une partition non fixée par τ a donc un stabilisateur
   trivial, et son orbite a p^k éléments.
2. **Points fixes de τ.** τ permute les blocs d'une partition fixée en conservant leurs tailles. Comme ces tailles
   sont distinctes, chaque bloc est τ-invariant, donc réunion de τ-cycles. Les points fixes correspondent donc
   bijectivement aux partitions de l'ensemble des np^{k−1} τ-cycles en blocs de tailles distinctes (les tailles sont
   multipliées par p). Cette bijection conserve le nombre de blocs.
3. **Conclusion.** Le poids w = 1 (A007837) ou w = (−1)^{blocs} (A185895) est constant sur chaque orbite. Donc
   Σ_X w ≡ Σ_{X^τ} w = a(np^{k−1}) (mod p^k). ∎

## Contrôle
`check.py` vérifie les congruences pour n·p^k ≤ 400 et p < 50, dans les deux cas.

## Statut
- A007837 : vraie.
- A185895 : la conjecture 3 est vraie ; les conjectures 1 et 2 (changements de signe aux nombres triangulaires) ne
  sont pas traitées.

## A032312 : même conjecture de Bala — vraie
L'e.g.f. est (Π_k (1 + x^k/k!))² : a(n) compte les façons de répartir [n] en deux couleurs, puis de partitionner
chaque couleur en blocs de tailles distinctes. L'argument précédent s'applique mot pour mot. τ préserve les
couleurs, et dans chaque couleur les tailles sont distinctes : chaque bloc est τ-invariant. Les points fixes
correspondent donc aux mêmes structures sur les np^{k−1} τ-cycles, et les autres orbites sont libres.
Contrôle : `check.py`, données de l'entrée et congruences pour n·p^k ≤ 400.

**Généralisation.** L'argument vaut pour toute e.g.f. de la forme Π_k (1 + c·x^k/k!)^j avec c entier, et pour
toute espèce dont les structures fixées par τ sont « en blocs de tailles distinctes ».
