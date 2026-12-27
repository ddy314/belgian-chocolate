"""Exact coefficient signs and the tangency brackets used at cap seven."""

from fractions import Fraction as Q
from itertools import product

from check_split import coefficients

LEFT, RIGHT = Q("0.71073327"), Q("0.71073328")
P, R = Q("0.989682"), Q("0.989684")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def poly(function, degree):
    return coefficients([Q(function(Q(i))) for i in range(degree+1)])


def bracket(function):
    """Enclose a quadratic in h using the specified sign of each coefficient."""
    a, b, c = poly(function, 2)
    values = [a+b*h+c*k*k for h, k in product((LEFT, RIGHT), repeat=2)]
    return min(values), max(values)


def coefficient_bounds(function, degree):
    rows = [poly(lambda x: function(x, Q(h)), degree) for h in range(3)]
    return [bracket(lambda h: rows[int(h)][i]) for i in range(degree+1)]


def F(d, e, h):
    w = d+e
    v = w*d-e
    g, k, l = 1-h*d+(1-h)*e, d-h*e, (1-h)*w-h
    a, b = (w+1)*g+v*l, d*(w+1)*g-(d-1-h)*v
    return a*k-b*g


def J(p, h):
    return (-h*h*p**2*(2*p+3)**2+2*h*(p**5-7*p**3-5*p**2+3*p)
            -2*p**5+4*p**4+14*p**3+9*p**2+2*p-3)


def derivative(p, h, order):
    a = poly(lambda x: J(p+x, h), 5)
    return a[1] if order == 1 else 2*a[2]


def tangency():
    for p, h in product(range(8), range(3)):
        require(F(2*p, p*p, h) == p*p*J(p, h), "upper edge")
    bounds = coefficient_bounds(lambda x, h: derivative(Q("0.85")+x, h, 2), 3)
    require(all(hi <= v for (_, hi), v in zip(bounds, [-5, 4, -5, -11])), "concavity")
    for p, a, b in ((P, 3, 5), (R, -8, -5)):
        lo, hi = bracket(lambda h: 10**6*derivative(p, h, 1))
        require(a < lo <= hi < b, "stationary point")
    require(J(P, LEFT) > Q(1, 10**8) and J(P, RIGHT) < -Q(4, 10**7), "tangency")
    require(Q("1.9263263")**2 < 3+LEFT < 3+RIGHT < Q("1.9263264")**2, "c")


def compact():
    def transformed(z, h):
        d = (Q("1.7")+4*z)/(1+z)
        offset = d*d/4 if top else 0
        f = poly(lambda e: F(d, e+offset, h), 3)
        require(f[3] == -d*(1-h), "concavity in e of the derivative")
        return (1+z)**degree*f[1]

    for top, limits in [(False, [3, 24, 52, 29]), (True, [2, 23, 86, 135, 89, 15])]:
        degree = len(limits)-1
        bounds = coefficient_bounds(transformed, degree)
        require(all(lo > v for (lo, _), v in zip(bounds, limits)), "compact range")


def unbounded():
    upper = [
        ((-35, -71, -1, -2), (-2, -4, -48, -18)),
        ((-31, -75, -26, -9), (-9, -1, -32, -13)),
        ((-9, -26, -15, -5), (-5, "-0.9", -7, -3)),
        (("-0.9", "-2.9", "-2.3", "-0.8"), ("-0.8", "-0.2", "-0.5", "-0.2")),
    ]

    def transformed(z, h):
        u = Q(5, 4)+z if tail else 5*z/(4*(1+z))
        a = poly(lambda x: F(4+x, (4+x)*u, h)/(4+x), 3)
        return a[j] if tail else a[j]*(1+z)**3

    for j, pair in enumerate(upper):
        for tail, limits in enumerate(pair):
            bounds = coefficient_bounds(transformed, 3)
            require(all(hi < Q(v) for (_, hi), v in zip(bounds, limits)), "unbounded range")


if __name__ == "__main__":
    tangency()
    compact()
    unbounded()
    print("PASS order seven, tangency and both polynomial sign tables")
