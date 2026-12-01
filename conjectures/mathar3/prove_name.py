# Troisième passage : g.f. donnée dans le NOM de l'entrée (« Expansion of … »). Même preuve que prove_all/prove_more.
import json, re, signal
import prove_all as pa, prove_more as pm
done = {**json.load(open("results.json")), **json.load(open("results2.json")), **json.load(open("egf_results.json"))}
res = {}
for A in pa.targets:
    if A in done: continue
    e = pa.E[A]
    m = re.match(r"(?:Expansion of|G\.f\.:?)\s*(?:g\.f\.\s*)?(.*?)(?:\s*[,;.]\s*(?:where|with|in powers|c\(x\) |M\(x\) ).*)?\.?$", e["name"])
    if not m or "x" not in m.group(1): continue
    rest = m.group(1)
    mm = re.search(r"[,;]?\s*(?:where|with)\s+(c\(x\)|M\(x\))", e["name"])
    e["formula"] = ["G.f.: " + rest] + e["formula"]
    signal.alarm(150)
    try:
        pm.res.clear(); pm.handle(A)
        if A in pm.res: res[A] = pm.res[A]
    except pa.TO: print(A, "| délai dépassé", flush=True)
    except Exception as ex: print(A, "| erreur", str(ex)[:60], flush=True)
    finally: signal.alarm(0)
json.dump(res, open("results3.json", "w"), indent=1, ensure_ascii=False)
pa.dump_cert("factor_cert.json")
ok = [A for A, v in res.items() if v["out"] and all(o[1] is not None and all(m < o[1] for m in o[2]) for o in v["out"])]
print(len(res), "avec g.f. exploitable dans le nom ;", len(ok), "prouvées :", " ".join(ok))
