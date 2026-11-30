# A237757 et A048285 : comptage depuis la définition, comparé aux g.f. de Bala, à la forme (★) et aux données OEIS.
import json, glob
from ps import F, mul, inv, P
E = {}
for f in glob.glob('../crawl/raw_*.json'): E.update(json.load(open(f)))
data = lambda A: [int(v) for v in E[A]['data'].split(',')]
def prodinv(polys, N):
    r = P({0: 1}, N)
    for p in polys: r = mul(r, inv(P(p, N), N), N)
    return r

# A237757 (offset 1) : énumération directe des partitions (nb de parts, plus petite part)
def parts(n, mn):
    if n == 0: yield (0, None); return
    for p in range(mn, n + 1):
        for k, m in parts(n - p, p): yield (k + 1, p)
N = 40
a1 = [sum(1 for k, m in parts(n, 1) if m is not None and 2*m == k) for n in range(N)]
g1 = [F(0)]*N
for n in range(5):
    t = prodinv([{0: 1, k: -1} for k in range(1, 2*n + 2)], N)
    sh = 2*(n + 1)**2
    for i in range(N - sh): g1[i + sh] += t[i]
assert a1 == g1 and a1[1:] == data('A237757')[:N - 1]

# A048285 (offset 0) : énumération des mots de Dyck, pics croissants au sens large
def dyck(n, u=0, d=0, h=0, p=''):
    if u == d == n: yield p; return
    if u < n: yield from dyck(n, u + 1, d, h + 1, p + 'U')
    if d < u: yield from dyck(n, u, d + 1, h - 1, p + 'D')
def peaks(p):
    h, out = 0, []
    for i, c in enumerate(p):
        h += 1 if c == 'U' else -1
        if c == 'U' and p[i+1:i+2] == 'D': out.append(h)
    return out
M = 13
a2 = [sum(1 for p in dyck(n) if all(s <= t for s, t in zip(peaks(p), peaks(p)[1:]))) for n in range(M)]
N2 = 60
bala, star = [F(0)]*N2, [F(0)]*N2
for n in range(N2):
    num = P({0: 1}, N2)
    for _ in range(n): num = mul(num, P({1: 1, 2: -1}, N2), N2)
    t = mul(num, prodinv([{0: 1, 1: -2, i: 1} for i in range(2, n + 2)], N2), N2)
    bala = [u + v for u, v in zip(bala, t)]
    s = prodinv([{0: 1, **{j: -1 for j in range(1, h + 1)}} for h in range(1, n + 1)], N2)
    for i in range(N2 - n): star[i + n] += s[i]
d2 = data("A048285")
assert a2 == bala[:M] and bala == star and [int(v) for v in bala][:len(d2)] == d2
print("A237757 : 40 termes OK ; A048285 : 13 termes (énumération), 60 termes (Bala = (★)), 30 = données OK")
