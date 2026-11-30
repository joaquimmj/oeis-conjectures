# Tableau des récurrences prouvées (depuis results.json) -> table.md
import json, re
from prove_all import E
R = {**json.load(open("results.json")), **json.load(open("results2.json"))}
rows = []
for A, v in R.items():
    if not (v["out"] and all(o[1] is not None and all(m < o[1] for m in o[2]) for o in v["out"])): continue
    for o in v["out"]:
        au = re.findall(r"_([^_]+)_, ([A-Z][a-z]{2} \d\d \d{4})", o[3] + next(l for l in E[A]["formula"] if l.startswith(o[3][:60])))
        who = "%s (%s)" % au[0] if au else "?"
        gau = re.findall(r"_([^_]+)_", v["gf"]); gau = gau[0] if gau else "entrée (sans signature)"
        rows.append("| %s | %s | n ≥ %d%s | %s |" % (A, who, o[1], " (fausse en n = %s)" % ", ".join(map(str, o[2])) if o[2] else "", gau))
open("table.md", "w").write("| Entrée | Conjecture | Prouvée pour | Source de la g.f. |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
print(len(rows), "lignes")
