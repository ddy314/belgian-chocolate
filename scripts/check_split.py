"""Expand the two sign polynomials for the mixed derivative of log height."""

from fractions import Fraction
from itertools import product
from math import comb


def numerator(k, y, c, t, endpoint):
    """Numerator after clearing the positive denominator. Here t = alpha^2."""
    b = t * (c + k - y) + c * k * y
    a = t * (1 - c*c + 2*c*k - 2*k*k) + 2*c**3*k - 3*c*c*k*k + k*k
    u = (2*y*b + 2*t*(1-y*y)) * (c-y) * (y-k)
    v = (1-y*y) * b * (2*c-3*y+k)
    n = (u+v) * (c-k)**2 - y*a*(c-y)*(y-k)**2
    if endpoint == 0:
        return n
    return c*n + 3*k*y*(t+c*c)*(c+1)*(c-k)*(c-y)*(k-y)**2


def from_velocity(k, y, c, t, endpoint):
    """Differentiate the velocity and residue before clearing denominators."""
    # R(x) = (x-c) F_k(x). The turn velocity is R'(c) + D R(c).
    res = (c*c-1)*k*(t+c*c)/(c-k)
    cr = ((2*c*k*(t+c*c)+(c*c-1)*(c*k-t))/(c-k)
          - res/(c-k) - 3*endpoint*res/(c-1))
    b = t*(c+k-y)+c*k*y
    f = (1-y*y)*b/((c-y)*(y-k))
    df = f*(-2*y/(1-y*y)+(c*k-t)/b+1/(c-y)-1/(y-k))
    # Differentiate log H(y) with y' = F_k(y) and t' = -2t(1+t).
    dh = (cr/c-2*y*f/(1-y*y)+(-2*t*(1+t)+2*y*f)/(t+y*y)-(cr-f)/(c-y))
    return (2*t-2*df+dh)*(c-y)**2*(c-k)**2*(y-k)**2*c**endpoint


def coefficients(values):
    """Convert samples at 0,...,n to coefficients by forward differences."""
    answer = [0] * len(values)
    basis = [Fraction(1)]
    for j in range(len(values)):
        for i, coeff in enumerate(basis):
            answer[i] += values[0] * coeff
        values = [b-a for a, b in zip(values, values[1:])]
        basis = [(a-j*b)/(j+1) for a, b in zip([0]+basis, basis+[0])]
    return answer


def expand(endpoint):
    sizes = (5, 5, 5+endpoint, 2)
    cells = list(product(*(range(n) for n in sizes)))
    samples = {p: numerator(p[0], p[1], 4+p[2], 9+p[3], endpoint) for p in cells}
    for axis, size in enumerate(sizes):
        for key in cells:
            if key[axis]:
                continue
            row = [key[:axis]+(n,)+key[axis+1:] for n in range(size)]
            samples.update(zip(row, coefficients([samples[p] for p in row])))

    # Multiply each monomial by (1+u)^4 after k=(u-1)/(u+1), and likewise for y.
    mat = [[sum((-1)**(i-a) * comb(i, a) * comb(4-i, j-a)
                for a in range(min(i, j)+1)) for i in range(5)] for j in range(5)]
    for axis in (0, 1):
        samples = {p: sum(v * samples[p[:axis]+(i,)+p[axis+1:]]
                          for i, v in enumerate(mat[p[axis]])) for p in cells}
    return samples


def main():
    for e, count, total in [(0, 230, 3_200_000), (1, 276, 16_000_000)]:
        for i, j, c, t in product(range(1, 6), range(1, 6), range(4, 9+e), (9, 10)):
            args = (Fraction(-i, 6), Fraction(j, 6), Fraction(c), Fraction(t), e)
            if from_velocity(*args) != numerator(*args):
                raise ValueError("velocity and cleared numerator disagree")
        a = expand(e)
        if not all(x.denominator == 1 and x >= 0 for x in a.values()):
            raise ValueError("coefficient sign or integrality")
        if sum(x > 0 for x in a.values()) != count or sum(a.values()) != total:
            raise ValueError("coefficient totals")
        if min(x for x in a.values() if x > 0) != 4 or a[1, 0, 0, 0] <= 0:
            raise ValueError("strict positivity")
    print("PASS split interaction, 230 and 276 positive coefficients")


if __name__ == "__main__":
    main()
