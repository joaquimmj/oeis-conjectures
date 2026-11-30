# Trois g.f. conjecturales de P. Bala : A237757 (2021), A048285 (2017), A167638 (2024)

## A237757 : partitions de n avec 2·(plus petite part) = nombre de parts

**Conjecture (Bala, 2021).** Σ_n a(n) qⁿ = Σ_{n≥0} q^{2(n+1)²} / Π_{k=1}^{2n+1} (1 − q^k).

**Preuve.** On classe ces partitions par leur plus petite part m ≥ 1. Une telle partition a 2m parts, toutes ≥ m,
dont au moins une vaut m. On retire m à chaque part : on obtient 2m entiers ≥ 0, dont au moins un est nul. C'est
donc une partition de n − 2m² en au plus 2m − 1 parts positives. L'opération est bijective : la réciproque ajoute
m à chacune des parts, après avoir complété par des zéros jusqu'à 2m parts. Par conjugaison, les partitions en au
plus j parts ont pour série 1/Π_{k=1}^{j}(1 − q^k). D'où Σ_{m≥1} q^{2m²}/Π_{k=1}^{2m−1}(1 − q^k), qui est la
formule de Bala avec m = n + 1. ∎

## A048285 : chemins de Dyck de demi-longueur n à pics croissants au sens large

**Conjecture (Bala, 2017, « checked up to x^50 »).**
Σ_n a(n) xⁿ = Σ_{n≥0} (x(1−x))ⁿ / Π_{i=2}^{n+1} (1 − 2x + x^i).

**Réécriture.** On a 1 − 2x + x^i = (1 − x)(1 − S_{i−1}), avec S_j = x + x² + … + x^j. Le produit sur
i = 2..n+1 contient donc (1 − x)ⁿ, qui se simplifie avec le numérateur, et la conjecture équivaut à

  Σ_n a(n) xⁿ = Σ_{H≥0} x^H Π_{h=1}^{H} 1/(1 − S_h).   (★)

**Preuve de (★).** On écrit un chemin non vide sous la forme U^{a₁}D^{b₁}U^{a₂}D^{b₂}…U^{a_k}D^{b_k}, avec tous
les aᵢ, bᵢ ≥ 1. On note h_i la hauteur du i-ème pic. Comme h_{i+1} = h_i − b_i + a_{i+1}, les pics sont croissants
au sens large si et seulement si d_i := a_{i+1} − b_i ≥ 0. Un tel chemin est donc déterminé, de façon bijective,
par les données suivantes :
- la hauteur a₁ = h₁ ≥ 1 ;
- une suite de couples (b_i, d_i), i = 1..k−1, avec 1 ≤ b_i ≤ h_i (vallée ≥ 0) et d_i ≥ 0, où
  h_{i+1} = h_i + d_i.

La descente finale vaut b_k = h_k = H, la hauteur du dernier pic, qui est aussi la hauteur maximale. La
demi-longueur vaut Σ a_i = a₁ + Σ_{i<k}(b_i + d_i) = H + Σ_{i<k} b_i.

On regroupe les étapes selon la hauteur h_i où elles partent. Les hauteurs visitées forment un ensemble
quelconque {h¹ < h² < … < H} ⊂ [1, H] contenant H. On a alors :
- en chaque hauteur visitée h < H, une suite non vide de b ∈ [1, h] (la dernière étape de cette suite porte le
  saut d > 0), de série S_h/(1 − S_h) ;
- en H, une suite éventuellement vide, de série 1/(1 − S_H) ;
- en chaque hauteur h < H non visitée, le facteur 1.

Les sauts d et a₁ totalisent H, d'où le facteur x^H. On somme sur les ensembles de hauteurs visitées avec
1 + S_h/(1 − S_h) = 1/(1 − S_h) : on trouve x^H Π_{h=1}^{H} 1/(1 − S_h). Le terme H = 0 est le chemin vide. On
somme enfin sur H. ∎

## A167638 : chemins de Dyck sans montée ni descente de longueur 1, sans pic à hauteur paire

**Conjecture (Bala, 2024).** A(x) = 1 + x³·exp(Σ_{n≥1} g(n, x) x^{2n}/n), avec g(n, x) = Σ_k C(n,k)² (1+x)^k.
La g.f. établie de l'entrée est A(x) = (1 + 2x − x³ − s)/(2x(1+x)), avec s = √(1 − 4x² − 2x³ + x⁶).

**Lemme (Narayana).** Soit G(t, y) l'unique série G = t + O(t²) telle que G = t(1+G)(1+yG) (série des
polynômes de Narayana). Alors exp(Σ_{n≥1} g_n(y) tⁿ/n) = G/t, avec g_n(y) = Σ_k C(n,k)² y^k.

*Preuve.* La racine de la quadratique ty·G² + (t(1+y) − 1)G + t = 0 qui s'annule en 0 est
G = (1 − t(1+y) − √Δ)/(2ty), avec Δ = 1 − 2t(1+y) + t²(1−y)². En dérivant G = t(1+G)(1+yG), on obtient
G′(1 − t(1 + y + 2yG)) = (1+G)(1+yG) = G/t. Or 1 − t(1+y) − 2tyG = √Δ, d'où t·G′/G = 1/√Δ. On utilise
ensuite la série génératrice classique Σ_{n≥0} g_n(y) tⁿ = 1/√Δ (polynômes de Legendre, ou Narayana au
carré). On en déduit t·d/dt log(G/t) = 1/√Δ − 1 = Σ_{n≥1} g_n(y) tⁿ. Les deux séries valent 1 en t = 0, d'où
l'égalité. ∎

**Preuve de la conjecture.** On prend t = x² et y = 1 + x. On a alors Δ = 1 − 4x² − 2x³ + x⁶ = s², et le lemme
donne exp(…) = G/x². Donc 1 + x³·G/x² = 1 + x(1 − 2x² − x³ − s)/(2x²(1+x)) = (1 + 2x − x³ − s)/(2x(1+x)),
c'est-à-dire la g.f. établie. ∎

`check_A167638.py` : comparaison des deux membres sur 60 termes (séries rationnelles exactes) avec les données
OEIS, et vérification du lemme en y = 2 et y = 3.

## Contrôles

`check.py` :
- A237757 : énumération des partitions jusqu'à n = 39 ;
- A048285 : énumération des mots de Dyck jusqu'à n = 12 ;
- comparaison avec les séries de Bala, la forme (★) et les données OEIS.

## Limites

- Les trois preuves sont élémentaires : une bijection, une décomposition par hauteur, et un calcul sur la
  série de Narayana. Le lemme sur la série de Narayana est classique (exp(Σ g_n tⁿ/n) en est la forme
  « exponentielle »).
- Pour A048285, Dastidar et Wallner (arXiv:2402.17849, 2024), cités dans l'entrée, étudient ces chemins et des
  compositions. La formule (★), dont les facteurs 1/(1 − S_h) sont des séries de compositions, y figure
  peut-être déjà ; je ne l'ai pas vérifié.
- Preuves relues seulement par l'auteur (une IA).
