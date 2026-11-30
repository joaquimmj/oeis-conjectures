# A066802 : conjecture de P. Bala (2022), C(6n,3n) = [xⁿ] G(x)^{2n} — vraie

**Énoncé.** G(x) = 1 + 10x + 81x² + … est la racine série de x·G² − (1 − 5x − 5x² + x³)·G + (1+x)⁴ = 0.
On a alors C(6n, 3n) = [xⁿ] G(x)^{2n}.

## Preuve
1. **Lagrange–Bürmann.** Pour F(x) = G(x)², avec F(0) = 1, on a
   Σ_n ([xⁿ] F(x)ⁿ) zⁿ = R(z) := 1/(1 − z·F′(w(z))), où w est la série solution de w = z·F(w) (Stanley, EC2 §5.4).
   On pose u = G(w), de sorte que w = z·u². En substituant dans l'équation de G, on obtient Q(z, u) = 0, de
   degré 8 en u et sans facteur carré. R est un élément explicite de ℚ(z)[u]/(Q) :
   F′(w) = 2u·G′(w), avec G′ = −P_w/P_u.
2. **Opérateur de C(6n, 3n).** On note a(n) = C(6n, 3n). Pour n ≥ 0, avec a(−1) = 0, on a
   p(n)·a(n) = q(n)·a(n−1), où p(n) = (3n−2)²(3n−1)²(3n)² et q(n) = Π_{i=0}^{5} (6n − i). Donc
   B(z) = Σ a(n)zⁿ est annulé par L = p(θ) − z·q(θ+1), avec θ = z d/dz.
3. **Calcul exact** (`verify.py`). L(R) réduit modulo Q vaut 0, avec du/dz = −Q_z/Q_u. Les coefficients r(n) de R
   vérifient donc p(n)·r(n) = q(n)·r(n−1). Comme p(n) ≠ 0 pour n ≥ 1 et r(0) = R(0) = 1 = a(0), on a r = a. ∎

## Contrôle
`verify.py` (sortie `verify.out`) vérifie aussi directement, par séries tronquées exactes,
[xⁿ] G^{2n} = C(6n,3n) pour 1 ≤ n < 18.

## Remarque
La même méthode (Lagrange, puis récurrence hypergéométrique vérifiée dans le corps algébrique) s'applique aux autres
conjectures de Bala de la forme a(n) = [xⁿ] G(x)^{kn}.
