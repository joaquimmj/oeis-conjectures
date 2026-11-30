# Lot 12 : sept conjectures anciennes (2009–2012) de forme close

Les sept preuves sont routinières : récurrences P-finies de f.g. algébriques ou D-finies, périodicité, calcul dans
ℤ[M]/(M³−1). Elles règlent pourtant des conjectures restées étiquetées comme telles depuis 2009–2012.
Contrôles : `verify.py` (sortie : `verify.out`).

## Récurrences de R. J. Mathar (2011–2012) : A047098, A025756, A054341, A048775

Méthode de `precalg/` (voir `precalg/proof.md`) : la récurrence Σ p_i(n) a(n−i) = 0 équivaut à
L(A) = polynôme de bas degré, avec L = Σ xⁱ p_i(θ+i). L(A) est réduit exactement dans ℚ(x)[Y]/(P), avec
Y′ = −P_x/P_Y. Dans les quatre cas, L(A) se réduit à un polynôme de degré < n₀. Il reste à établir l'équation P.

- **A047098**, a(n) = 2C(3n,n) − Σ_{k≤n} C(3n,k). Soit w = x(1+w)³. Par Lagrange,
  Σ_n [tⁿ]F(t)φ(t)ⁿ xⁿ = F(w)/(1 − xφ′(w)) avec φ = (1+t)³, ce qui donne
  Σ C(3n,n)xⁿ = (1+w)/(1−2w) et Σ_n (Σ_{k≤n} C(3n,k))xⁿ = (1+w)/((1−w)(1−2w)).
  D'où A = (1+w)/(1−w), donc w = (A−1)/(A+1). L'équation w = x(1+w)³ devient (8x−1)A³ − A² + A + 1 = 0
  (l'équation de Somos, ainsi prouvée). La récurrence est prouvée pour n ≥ 3.
- **A025756**, g.f. 3/(2 + (1−9x)^{1/3}) (définition de l'entrée). Avec u = 3/Y − 2, on a u³ = 1 − 9x, d'où
  P = (3 − 2Y)³ − (1 − 9x)Y³. La récurrence est prouvée pour n ≥ 3.
- **A054341**, g.f. 1/(1 − 2x − x²c(x²)) (A054336 : polynômes de ligne en x = 1). Avec C = c(x²), on a
  x²C² − C + 1 = 0 et x²C = 1 − 2x − 1/Y, d'où P = ((1−2x)Y − 1)² − Y((1−2x)Y − 1) + x²Y². La récurrence est
  prouvée pour n ≥ 2.
- **A048775**, a(n) = C(2n+1, n+1) − (n+1) (définition), avec a(0) = 0. On a
  A = (1/(2x))(1/√(1−4x) − 1) − 1/(1−x)², d'où P = (2x(Y(1−x)² + 1) + (1−x)²)²(1−4x) − (1−x)⁴. Ici
  P_Y(0, ·) = 0, mais c'est sans importance : la réduction L(A) ≡ polynôme vaut pour toute racine de P, donc pour
  la f.g. explicite. La récurrence est prouvée pour n ≥ 4, ce qui contient son domaine naturel n ≥ 5.

## A002104 (Mathar, 2012) : a(n) − (n+1)a(n−1) + 2(n−1)a(n−2) − (n−2)a(n−3) = 0

La e.g.f. est f = −log(1−x)eˣ. On pose g = (1−x)(f′ − f) = eˣ. Alors g′ = g, ce qui donne
(1−x)f″ − (3−2x)f′ + (2−x)f = 0. Le coefficient de xⁿ/n! fournit
a(n+2) − (n+3)a(n+1) + 2(n+1)a(n) − n·a(n−1) = 0, pour n ≥ 0 (le terme a(−1) a le coefficient 0). En décalant
de 2, on obtient la récurrence pour tout n ≥ 2. ∎

## A008676 (Layman, 2009) : a(n) = ⌊2(n+3)/3⌋ − ⌊3(n+3)/5⌋

a(n) compte les j ≥ 0 tels que 5j ≤ n et 5j ≡ n (mod 3), c'est-à-dire j ≡ 2n (mod 3), avec j ≤ n/5. Remplacer
n par n + 15 ajoute trois entiers consécutifs à l'intervalle, sans changer la classe 2n mod 3 ; donc
a(n+15) = a(n) + 1. Le membre de droite augmente aussi de 10 − 9 = 1. On vérifie les cas n = 0..14. ∎

## A057083 (Sykora, 2012) : si M³ = 1, alors (1−M)ⁿ = A057681(n) − A057682(n)M + z(n)M², avec z(n+2) = a(n)

On développe dans ℤ[M]/(M³ − 1) ; l'identité vaut donc pour tout endomorphisme tel que M³ = 1. On a
(1−M)ⁿ = Σ_j C(n,j)(−1)^j M^{j mod 3}. Les coefficients de 1 et de M sont Σ_k (−1)^k C(n,3k) = A057681(n) et
−Σ_k (−1)^k C(n,3k+1) = −A057682(n). Pour z, on pose N = 1 − M : (1−N)³ = 1 donne N³ = 3N² − 3N. Donc
z(n) = 3z(n−1) − 3z(n−2) pour n ≥ 3, avec z(2) = 1 et z(3) = 3 = a(0), a(1). C'est la récurrence de la g.f.
1/(1 − 3x + 3x²). ∎

## Limites

- **Déjà réglées (audit a posteriori).** Pour A047098, l'entrée contient « Conjecture verified using the
  differential equation… ». Pour A057083, Bala (2016) note que la conjecture de Sykora « follows easily ». Ces deux
  entrées ne sont pas comptées ; la preuve de la cubique de Somos pour A047098 reste valable.

- Ces preuves sont routinières. L'intérêt est seulement que les conjectures restaient ouvertes dans les entrées.
- Preuves relues seulement par l'auteur (une IA).
