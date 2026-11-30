# Lot 13 : 133 récurrences nouvelles vraies et une mixte (A108630) P-finies conjecturées par R. J. Mathar (2011–2020), prouvées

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

## g.f. donnée dans le nom de l'entrée (`prove_name.py`, 21 entrées)

Pour ces entrées, la série génératrice figure dans le nom (« Expansion of … »), qui en est donc la définition.
On applique la même preuve (`prove_more.handle`), sans hypothèse supplémentaire sur la provenance.
Contrôle : `check3.py results3.json` (sortie `check3.out`, 0 échec).

## g.f. définies par réversion de série (`prove_rev.py`, 9 entrées)

On traduit chaque définition de l'entrée en équation P(x, Y) = 0 (avec B = rév(…) et, selon le cas, A = B/x,
A = B² ou A = 1 + B). Les variables auxiliaires sont éliminées par résultant.
- A085614 : Y − 3Y² + 2Y³ = x.
- A158826 : F₃(Y) = x, avec F₁(u) = u(1 − u).
- A200312 : (1 + xY²)² = Y²(1 − 12x²Y²).
- A218045 : (2x − B)² = B²(1 − 4B − 4B²), avec A = B².
- A368633 : (1 + 4B − 6B² − 2x)² = 1 + 4B − 4B², avec B = xY.
- A392211 : (3 + 14Y − 20Y² − 8x)² = 9(1 + 4Y − 4Y²).
- A006605 : B/M(B) = x (M de Motzkin), avec B = xY, d'où x²Y⁴ + xY² − Y + 1 = 0.
- A006343 : B = x(1 + B²C(B)) (C de Catalan), avec B = xY.
- A098746 : B = x(1+B)c(B/(1+B)), avec A = 1 + B.

Quand on lève un radical au carré, on peut introduire des racines parasites ; le facteur retenu est celui que
la série des données satisfait. Contrôle : `check4.py` (données prolongées à 120 termes, P = 0 mod x¹¹⁰ ;
réversion directe pour A085614), 0 échec.

## g.f. transcrites à la main (`prove_man.py`, 16 entrées)

Le lecteur automatique rate des notations comme C^4, « where q = sqrt(1−4z²) » ou « G = 1 + zG + z²G(G−1) ». Ces
g.f. sont donc transcrites à la main dans `prove_man.py` ; la source de chacune est le nom ou une formule de
l'entrée, et elle est confrontée aux données. Une série auxiliaire G est éliminée par résultant. Les
récurrences écrites sous la forme « n·a(n) = … » sont remises sous la forme « … = 0 ».

**A108630 (mixte).** Telle qu'écrite, avec l'offset 1 de l'entrée, la récurrence de Mathar est fausse : elle
échoue en n = 7, 8, 9, … sur les données. Elle devient vraie après le décalage b(m) = a(m−1), c'est-à-dire pour
la g.f. x·A(x) : elle est alors prouvée pour m ≥ 7. Mathar a vraisemblablement utilisé l'offset 0.

**Non traitées.**
- A045994 : la g.f. 1/(1 − x(1+x)M(x)) de l'entrée ne coïncide pas avec les données (1, 1, 3, 8, … contre
  1, 1, 3, 7, …) ; la formule de l'entrée semble donc erronée.
- A187259 : la récurrence est tronquée dans l'entrée même.
- A072100 : aucun facteur de l'équation ne colle aux données.

Contrôle : `check5.py`, 0 échec.

## Formes closes hypergéométriques (`hyper.py`, 6 entrées)

A034267, A060774 (deux récurrences), A228329, A228330, A228331, A228333. L'entrée donne a(n) = Σ c_i h_i(n), où
les h_i sont des produits de binômes et de fractions rationnelles en n. Pour chaque h_i, Σ_k p_k(n) h_i(n−k)/h_i(n)
se réduit (combsimp) à la fraction rationnelle nulle. La récurrence vaut donc dès que tous les h_i(n−k) sont
génériques ; les petits n sont décidés par les données. Pour A060774, a(0) = 1 n'obéit pas à la forme close : la
première récurrence est fausse en n = 4 et vraie pour n ≥ 5, et la seconde est fausse en n = 2 et vraie pour
n ≥ 3. Contrôle : `check_hyper.py` (forme close en entiers exacts, récurrence testée jusqu'à n = 299), 0 échec.

## Suites à série génératrice exponentielle (`egf2.py`, 9 entrées)

A000704, A000986, A002627, A010845, A080894, A111942, A227918, A272261, A278992. L'e.g.f. de l'entrée s'écrit
f = Σ_i R_i e^{H_i}, avec R_i et H_i dans ℚ(x)[s]/(s² − Δ) (pour A111942, on a aussi un terme R·T, avec
T = arccos(1 − x²/2) et T′ = 1/√(1 − x²/4)). On pose b(n) = a(n)/n! et on note r l'ordre de la récurrence. Alors
Σ p_k(n) a(n−k) = (n−r)!·Σ q_k(n) b(n−k), avec q_k(n) = p_k(n)·Π_{j=k}^{r−1}(n−j), qui sont des polynômes.
L'opérateur L = Σ x^k q_k(θ+k) s'applique terme à terme, de façon exacte, grâce à (R e^H)′ = (R′ + R H′) e^H.
Dans les 9 cas, tous les coefficients des termes exponentiels non triviaux sont nuls, et la partie restante est
un polynôme de degré D. La récurrence vaut donc pour n ≥ max(D+1, r). Pour A111942, Mathar annonçait n > 2 : la
récurrence est prouvée pour n ≥ 3 et elle est effectivement fausse en n = 2. Contrôle : `check_egf.py`
(développement de la formule d'origine par sympy, comparé aux données) ; sortie : `check_egf.out`.

## Contrôle indépendant (`check.py`/`check.out` pour le premier passage, `check2.py`/`check2.out` pour le second)

- Développement de chaque g.f. par `sympy.series`, comparé aux données OEIS (25 termes).
- Second passage : P reconstruit depuis la ligne de l'entrée, élimination de g par résultant.
- Prolongement des données par la récurrence jusqu'à 120 termes (tous entiers), et vérification que la série
  prolongée annule l'équation P, recalculée et non factorisée, modulo x¹¹⁰.

## Limites

- **Déjà réglées (audit a posteriori).** A010845, A105695, A162477 et A166587 sont prouvées ici, mais l'entrée
  signale déjà que la récurrence découle d'une équation différentielle ou d'une récurrence plus courte. Elles ne
  sont pas comptées.

- **Provenance des g.f.** La preuve suppose la g.f. explicite donnée dans l'entrée. Pour la plupart des entrées,
  c'est la formule d'origine, sans signature. Pour les autres, elle est signée (van Hoeij, Stephan, Kruchinin, Deléham,
  Hanna, Stanley, Bevan, Russell, Eremin, Deutsch, etc.) et présentée comme un fait, non comme une conjecture. Le
  contrôle confirme qu'elle coïncide avec toutes les données. Je n'ai pas reprouvé chaque g.f. depuis la
  définition combinatoire.
- Les preuves sont mécaniques. Leur seul intérêt est que ces 86 conjectures restaient ouvertes dans les entrées.
- Vérifié seulement par l'auteur (une IA) et par les deux programmes.
