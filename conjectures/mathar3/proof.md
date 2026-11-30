# Lot 13 : 77 récurrences P-finies conjecturées par R. J. Mathar (2011–2020), prouvées

**Entrées.** Voir `table.md` : entrée, auteur et date de la conjecture, domaine prouvé, source de la g.f.
Il s'agit de toutes les entrées du crawl qui ont une récurrence conjecturée « Conjecture: … a(n−1) … = 0 », sans
mention de preuve ni de vérification ultérieure, et une g.f. algébrique explicite exploitable. Sur 253 cibles,
50 ont une g.f. explicite (48 prouvées, `prove_all.py`). Un second passage (`prove_more.py`) traite les g.f.
données par une équation (« satisfies »), par une série auxiliaire (« where g = 1 + z g + … »), sous forme
enchaînée (« a = b »), ou avec un décalage d'offset : 29 de plus sont prouvées, soit 77 au total. A202020 ne se réduit pas à un polynôme, et A025754 et A025755
(racines 9e et 10e) dépassent le délai de calcul.

## Méthode (`prove_all.py`, exacte)

1. **Équation algébrique.** La g.f. explicite de l'entrée (avec radicaux, c(x) de Catalan, M(x) de Motzkin) est
   lue par sympy. Chaque radical b^{p/q} est remplacé par r^p, avec la relation r^q = b, puis éliminé par
   résultant. On obtient P(x, Y), dont la g.f. est racine. On garde le facteur irréductible de P satisfait par la
   série des données (20 termes).
2. **Réduction de l'opérateur.** On utilise le même code que `precalg/` (voir `precalg/proof.md`). La récurrence
   Σ p_i(n) a(n−i) = 0 équivaut à L(A) = polynôme, avec L = Σ xⁱ p_i(θ+i) et θ = x d/dx. On réduit L(A)
   exactement dans ℚ(x)[Y]/(P), avec Y′ = −P_x/P_Y. La réduction est valable pour toute racine de P, donc pour
   la g.f. explicite. Dans les 77 cas, L(A) est un polynôme de degré d ; la récurrence vaut donc pour tout
   n ≥ d + 1 (et pour n ≥ offset + ordre). C'est la colonne « Prouvée pour ».
3. **Petits n.** En dessous de ce seuil, la récurrence est testée sur les données. Elle échoue pour quelques
   valeurs, indiquées dans le tableau : A105695, A109263, A174195, A210474, A228771, A244884, A257104, A128652,
   A247471, A386368. Les auteurs ne
   précisait pas de domaine ; ces conjectures sont donc vraies à partir du seuil indiqué.

## Contrôle indépendant (`check.py`/`check.out` pour le premier passage, `check2.py`/`check2.out` pour le second)

- Développement de chaque g.f. par `sympy.series`, comparé aux données OEIS (25 termes).
- Second passage : P reconstruit depuis la ligne de l'entrée, élimination de g par résultant.
- Prolongement des données par la récurrence jusqu'à 120 termes (tous entiers), et vérification que la série
  prolongée annule l'équation P, recalculée et non factorisée, modulo x¹¹⁰.

## Limites

- **Provenance des g.f.** La preuve suppose la g.f. explicite donnée dans l'entrée. Pour la plupart des entrées,
  c'est la formule d'origine, sans signature. Pour les autres, elle est signée (van Hoeij, Stephan, Kruchinin, Deléham,
  Hanna, Stanley, Bevan, Russell, Eremin, Deutsch, etc.) et présentée comme un fait, non comme une conjecture. Le
  contrôle confirme qu'elle coïncide avec toutes les données. Je n'ai pas reprouvé chaque g.f. depuis la
  définition combinatoire.
- Les preuves sont mécaniques. Leur seul intérêt est que ces 77 conjectures restaient ouvertes dans les entrées.
- Vérifié seulement par l'auteur (une IA) et par les deux programmes.
