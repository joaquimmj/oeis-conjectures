# A103885 : conjecture de P. Bala, a(n) = −[xⁿ] G(x)^{−n} (n ≥ 1), G = f.g. de A144097 — vraie

**Données.** a(n) = [x^{2n}] f(x)ⁿ avec f = (1+x)/(1−x). G = 1 + 2x + 14x² + … vérifie G = 1 + x(G³ + G⁴).

## Preuve
1. **Côté gauche (résidus).** Pour |z| petit, Σ_n a(n)zⁿ = (1/2πi)∮ x dx/(x² − z f(x)). La somme porte sur les deux
   petites racines de w²(1−w) = z(1+w), c'est-à-dire w³ − w² + zw + z = 0. Avec z = w²(1−w)/(1+w) sur une racine,
   le résidu vaut g(w) = (1 − w²)/(2(1 − w − w²)). Donc A(z) = Tr(g) − g(v), où v est la grande racine
   (v(0) = 1) et Tr la trace du corps cubique ℚ(z)(v), calculée par les formules de Newton.
2. **Côté droit (Lagrange).** Avec H = 1/G, on a Σ_n [xⁿ]Hⁿ zⁿ = 1/(1 − z H′(w)), où w = zH(w). En posant
   u = G(w), on a w = z/u, et u vérifie z u³ + z u² − u + 1 = 0. La série cherchée,
   R = 2 − 1/(1 − zH′(w)), vaut 2 − 1 = 1 en n = 0 et −[xⁿ]Hⁿ pour n ≥ 1. C'est un élément explicite de ℚ(z)(u).
3. **Opérateur.** On note L l'opérateur de la récurrence d'ordre 2
   n(2n−1)(5n²−15n+11)·a(n) = 2(55n⁴−220n³+296n²−152n+24)·a(n−1) + (n−2)(2n−3)(5n²−5n+1)·a(n−2).
   Les réductions exactes (`verify.py`) donnent L(A) = −4z = L(R). Donc L(A − R) = 0.
4. **Conclusion.** Le coefficient de tête n(2n−1)(5n²−15n+11) ne s'annule pour aucun n ≥ 1 (le discriminant 5 n'est
   pas un carré). Les coefficients de A − R sont donc déterminés par A(0) − R(0) = 1 − 1 = 0. Ainsi A = R, ce qui
   est la conjecture. ∎

## Contrôle
`verify.py` (sortie `verify.out`) vérifie aussi directement, par séries tronquées exactes, −[xⁿ]G^{−n} = a(n) pour
1 ≤ n < 25.

## Remarque
La récurrence d'ordre 2 (Kotesovec) n'est pas supposée : elle sert seulement d'opérateur commun, annulant exactement
les deux côtés.
