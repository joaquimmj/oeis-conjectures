# A086398 : conjecture de C. Kimberling (2017) — vraie

**Conjecture.** A086398 est la suite des positions des 1 dans le point fixe A285301 de 0 → 10, 1 → 1000, et
−1 < n(1+√3) − a(n) < 4 pour n ≥ 1.

## Preuve
1. **Identification : travaux antérieurs, non dus à nous.**
   - A285301, précédé d'un 0, donne A284751 (preuve de Dekking dans A285301, par conjugaison de morphismes). Les
     positions des 1 dans A285301 sont donc celles de A284751 diminuées de 1, c'est-à-dire A284753(n) − 1.
   - a(n) = A284753(n) − 1 (Fokkink–Joshi, cité dans l'entrée).
   - A284753(n) = 2·A026363(n) (Dekking, A284753).

   D'où a(n) = 2·A026363(n) − 1, et la première partie de la conjecture.
2. **Bornes : la partie nouvelle.** D(n) := n(1+√3) − a(n) = 2·[n(1+√3)/2 − A026363(n)] + 1. Le lot 6
   (`kimberling/proof.md`, calcul exact de Dumont–Thomas) donne l'encadrement −1 < n(1+√3)/2 − A026363(n) ≤
   (1+√3)/2, la borne −1 n'étant pas atteinte. Donc −1 < D(n) ≤ 2 + √3 ≈ 3,732 < 4. ∎

## Contrôle
`check.py` vérifie, sur 10⁶ termes calculés depuis la définition :
- l'identité a(n) = 2·A026363(n) − 1 ;
- les extrêmes observés −0,9653 et 3,7067.

## Limites
L'identification repose sur Fokkink–Joshi (non lu ici) et sur Dekking. La borne supérieure 2 + √3 est celle
de A026363, transportée.
