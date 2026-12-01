# A101513: closed-form version of the induction step H(n) => H(n+1), valid for every n >= 2400.
# Uses only: Montgomery-Vaughan  pi(x+y)-pi(x) <= 2y/log y  (y > 1),
#            Rosser-Schoenfeld   pi(x) < 1.25506 x/log x     (x > 1).
# (a) L(1-2/log L) <= K_{n-1} <= n-1 and L -> L(1-2/log L) is increasing, so L_{n-1} <= 2(n-1)
#     as soon as log(2(n-1)) > 4.  Hence y = L_{n-1}/2 + 1 <= n and P_n <= 2y/log y <= 2n/log n.
# (b) v = v_{n+1} satisfies v(1 - 1.25506/log v) <= (n+1)(n+2)/2.  If v >= 10^6 the factor is >= c below,
#     so sqrt(v) <= (n+2)/sqrt(2c); if v < 10^6, sqrt(v) < 1000 < (n+2)/sqrt(2c) for n >= 2400.
# (c) The step needs K_n = n - P_n >= sqrt(v_{n+1}) + 1, implied by g(n) = n(1 - 1/sqrt(2c) - 2/log n)
#     - 2/sqrt(2c) - 1 >= 0.  g is increasing once 1 - 1/sqrt(2c) > 2/log n, so it suffices to check g(2400).
from fractions import Fraction
import math
c = 1 - 1.25506 / math.log(10**6)
k = 1 / math.sqrt(2 * c)
print('c =', c, ' 1/sqrt(2c) =', k)
assert math.log(2 * 2399) > 4
def g(n): return n * (1 - k - 2 / math.log(n)) - 2 * k - 1
assert 1 - k > 2 / math.log(2400)          # g increasing on [2400, oo)
print('g(2400) =', g(2400), ' g(2399) =', g(2399))
assert g(2400) > 0.5                       # margin far above floating-point error
first = min(n for n in range(1500, 3000) if all(g(m) > 0 for m in range(n, 3000)))
print('g > 0 from n =', first)
print('OK: H(n) => H(n+1) for all n >= 2400; base case H(n), 3 <= n <= 2500, by sim.py 2500')
