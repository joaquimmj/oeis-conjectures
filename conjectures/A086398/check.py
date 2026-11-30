# A086398 : définition (règle +2/+2/+4), identité a(n) = 2*A026363(n) - 1 (Fokkink-Joshi + Dekking) et bornes
# -1 < n(1+sqrt3) - a(n) <= 2 + sqrt3 (conséquence du lot 6 pour A026363). Contrôle sur 10^6 termes.
from math import isqrt
N = 10**6
a, S = [None, 1], {1}
for n in range(2, N + 1):
    if n in S: v = a[-1] + 2
    elif (n - 1) not in S: v = a[-1] + 2
    else: v = a[-1] + 4
    a.append(v); S.add(v)
# A026363 : positions de 1 dans le point fixe de 0->11, 1->101 (A285430), commençant par 1
w = "1"
while len(w) < 2 * N + 10: w = "".join({"0": "11", "1": "101"}[c] for c in w)
p = [i + 1 for i, c in enumerate(w) if c == "1"]
assert all(a[n] == 2 * p[n - 1] - 1 for n in range(1, N + 1))
r = 1 + 3**0.5
D = [n * r - a[n] for n in range(1, N + 1)]
print("min %.6f max %.6f (bornes prouvées : > -1 et <= 2+sqrt3 = %.6f)" % (min(D), max(D), 2 + 3**0.5))
assert min(D) > -1 and max(D) <= 2 + 3**0.5 + 1e-9
print("OK")
