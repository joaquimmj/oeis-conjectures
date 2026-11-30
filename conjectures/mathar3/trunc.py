# P(x, A(x)) mod x^N par Horner sur séries tronquées (entiers/rationnels), sans développement symbolique.
import sympy as sp
def mulT(a, b, N):
    c = [0] * N
    for i, u in enumerate(a[:N]):
        if u:
            for j, v in enumerate(b[:N - i]): c[i + j] += u * v
    return c
def evalP(P, x, Y, A, N):
    Pp = sp.Poly(P, Y)
    acc = [0] * N
    for cj in Pp.all_coeffs():                      # Horner : acc = acc*A + c_j(x)
        acc = mulT(acc, A, N)
        cx = sp.Poly(cj, x).all_coeffs()[::-1]
        for k, t in enumerate(cx[:N]): acc[k] += t
    return acc
