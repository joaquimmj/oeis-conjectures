# A002414 et A002467 : f.g. et formule conjecturées par S. Plouffe (1992, 1993) — vraies (immédiates)

**A002414** : a(n) = n(n+1)(2n−1)/2, avec la f.g. conjecturée x(1+5x)/(1−x)⁴. Comme a(n) est un polynôme de degré 3,
(1−x)⁴·Σ a(n)xⁿ est un polynôme de degré ≤ 3. Le calcul donne x + 5x², d'où l'égalité. Contrôle sur 60 termes.

**A002467** : a(n) = n! − D(n), où D(n) est le nombre de dérangements, donc le nombre de permutations ayant un point
fixe. La formule conjecturée est a(n) = round((1 − 1/e)·n!). On a n!/e = D(n) + ε_n avec
|ε_n| = |Σ_{k>n} (−1)^k n!/k!| < 1/(n+1) ≤ 1/2 pour n ≥ 1. Donc (1 − 1/e)·n! = a(n) − ε_n, dont l'entier le plus
proche est a(n). Contrôle sur 60 termes.

**Apport nul** : ces énoncés étaient marqués « conjectured » mais sont classiques.
