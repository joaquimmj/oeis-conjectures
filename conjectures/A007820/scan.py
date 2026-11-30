# A007820 : a(n) = S(2n, n). Conjecture (Bala 2025) : a(2n+1) divisible par (2n+1)^2. Test exact de S(2m, m) mod m^2, m impair.
import sys
from sympy.functions.combinatorial.numbers import stirling
M = int(sys.argv[1])
bad = [m for m in range(1, M + 1, 2) if stirling(2 * m, m) % (m * m)]
print("m impairs <= %d en échec :" % M, bad[:20], len(bad))
