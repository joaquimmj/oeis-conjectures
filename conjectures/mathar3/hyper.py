# Sixième passage : a(n) = Σ c_i h_i(n), h_i hypergéométriques (forme close de l'entrée). Pour chaque h_i,
# Σ_k p_k(n) h_i(n−k)/h_i(n) est une fraction rationnelle en n (combsimp) ; si elle est nulle, L(h_i) = 0
# là où les binômes sont « génériques » ; les petits n sont contrôlés sur les données.
import re, json
import sympy as sp
from prove_all import E, parse_rec, n
B = sp.binomial
H = {   # forme close et sa source dans l'entrée
 "A034267": [B(2*n, n + 1)*(n**2 + n + 1)/(n + 2)],
 "A060774": [6*B(3*n, n), -6*B(2*n, n)],
 "A228329": [B(4*n, 2*n)*(3*n + 1)/(2*n + 1)],
 "A228330": [B(4*n, 2*n)*(15*n**3 + 15*n**2 + n - 1)/((2*n + 1)*(4*n - 1))],
 "A228331": [B(2*n, n)**2*(2*n + 1)*(3*n**2 + n - 1)/(2*n - 1)],
 "A228333": [B(2*n, n)**2*(2*n + 1)*(6*n**3 + 6*n**2 - 1)/(2*n - 1)],
}
res = {}
for A, hs in H.items():
    e = E[A]; d = [int(v) for v in e["data"].split(",")]; off = int(e["offset"].split(",")[0])
    # la forme close peut ne pas valoir pour les tout premiers termes (A060774 : a(0) = 1) : f0 = premier indice
    # à partir duquel elle coïncide avec toutes les données
    fv = [sp.simplify(sum(h.subs(n, m) for h in hs)) for m in range(off, off + len(d))]
    f0 = off + max([i + 1 for i in range(len(d)) if fv[i] != d[i]] or [0])
    out = []
    for rl in [l for l in e["formula"] if "onjectur" in l and "a(n-1)" in l]:
        terms = parse_rec(re.sub(r"\s*,\s*n\s*>=?\s*\d+", "", rl.replace("^", "**").replace("recurrence:", "recurrence")))
        r = max(terms)
        zero = all(sp.simplify(sp.combsimp(sum(p * h.subs(n, n - k) for k, p in terms.items()) / h).rewrite(sp.gamma)) == 0 for h in hs)
        bad = [m for m in range(off + r, off + len(d)) if sum(terms[k].subs(n, m) * d[m - off - k] for k in terms) != 0]
        # au-delà de f0 + r + 2 tous les binômes sont génériques et le rapport h(n−k)/h(n) vaut sa forme gamma ;
        # en deçà, les données décident (aucun échec au-dessus du seuil retenu)
        npr = max([f0 + r] + [m + 1 for m in bad]) if zero else None
        out.append(dict(zero=zero, bad=bad, rec=rl[:110], proved_from=npr))
        print(A, "| Σ p_k h(n−k)/h(n) = 0 :", zero, "| forme close dès n =", f0, "| échecs données :", bad[:5], "| prouvée pour n >=", npr)
    res[A] = dict(form_from=f0, out=out)
json.dump(res, open("hyper_results.json", "w"), indent=1, ensure_ascii=False)
