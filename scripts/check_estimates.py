"""Rational checks on scalar estimates in the odd-cap comparison."""

from fractions import Fraction as Q
from math import factorial, isqrt


def require(test, message):
    if not test:
        raise ValueError(message)


def exponential(x):
    """Upper sum through degree 16 and a geometric tail."""
    require(0 <= x < 18, "exponential argument")
    return (sum(x**k / factorial(k) for k in range(17))
            + x**17 / (factorial(17)*(1-x/18)))


def series(x):
    """Bracket arctan by consecutive alternating sums, including for x < 0."""
    require(abs(x) < 1, "arctangent argument")
    a = sum((-1)**k * x**(2*k+1)/(2*k+1) for k in range(12))
    b = a + x**25/25
    return min(a, b), max(a, b)


def pi_bounds():
    # Machin's identity.
    a, b = series(Q(1, 5))
    c, d = series(Q(1, 239))
    lo, hi = Q("3.14159265"), Q("3.14159266")
    require(lo < 16*a-4*d < 16*b-4*c < hi, "pi")
    return lo, hi


def weights():
    """L-ANGLE-WEIGHT, from the nonreal pair to the last quadratic."""
    d = Q(".152")
    require(4*(1-Q(".9808348")**2) < d < Q(4, 26), "cap twenty")
    c, p = Q(5, 2), Q(1, 5)
    require((2*(1+p*p)*(c+p))**2 < Q("2.09")**2*(1+c*c), "pair modulus")

    def limit(x):
        return 2*(c+x)*(c*(1-x*x)-2*x)/((1+c*c)*(1+x*x))

    require(limit(Q(".18")) < Q("1.48") and limit(Q(0)) < Q("1.73"), "endpoints")
    require(4*Q(".18")**2/(1+Q(".18")**2) < Q(".13"), "small reciprocal height")

    def excluded(a, b):
        # (a^(1/3)+b^(1/3))^3 > z iff z-a-b < (27abz)^(1/3).
        z = Q("2.09")
        require((z-a-b)**3 < 27*a*b*z, "incompatible lambda and mu")

    excluded(1, Q(".023"))
    require(1-d*exponential(Q("1.8")) > Q(".023"), "large lambda")
    excluded(Q("1.8"), Q(".001"))
    for x in (Q("1.8"), Q("2.09")):
        require((1-d)*exponential(x/1000)+d*exponential(x+Q(".001")) < x, "convexity")

    require(1-d*exponential(Q(1)) > Q(".58"), "small lambda")
    excluded(Q(".09"), Q(".58"))
    h = d*exponential(Q(".09"))
    require((1-d-Q(".6"))*(1-h) > h, "mu above 1.2")
    excluded(Q(".011"), Q("1.2"))
    require(exponential(Q(".011")) < Q("1.012")
            and exponential(Q(".011")*Q("1.73"))*Q(".98") < 1, "ratio bounds")
    for a, upper, gap in ((d, Q("1.48"), Q(".007")), (Q(".13"), Q("1.73"), Q(".04"))):
        require((1-a-upper/3)*(1-a) > a, "increasing in the ratio")
        for mu in (Q("1.2"), upper):
            v = Q(".98")*mu
            h = a*Q("1.012")
            require((1-a-mu/3)*((1-a)*v-h)-h-a*v > gap, "quadratic endpoint")


def collar(lo):
    """L-PROJECTION-MOTION and T-HEIGHT-GAP."""
    tau = Q(1, 10000)
    require(Q(1, 260*40) < tau, "small log gap")
    m = Q("1.501")
    require(1/(Q(2, 3)-tau) < m, "mass")
    s = Q("1.0295")
    require((s/6)**2 < s-1 and s*(1+m*tau) < Q("1.03"), "Cauchy transform")
    require(2*m+1+2*(1+m*tau) < Q("6.1") and 2*m+Q("18.9") < 22, "motion")
    length = (Q("56.2")+132/Q("1.57"))/260+Q("8.24")/Q("18.9")
    require(length < Q(".977") < Q(74, 75), "exceptional length")
    require(Q("3.14")+11*tau < lo, "argument range")


def prices(lo, hi):
    """L-SPLIT-PRICE and L-HIGH-SPLIT, including the slit comparison."""
    require(series(Q(".52"))[0] > Q(".15")*hi
            and Q(".52")**2*exponential(Q(".4")*hi) < 1, "first slit height")
    require(series(Q(".175"))[0] > Q(".055")*hi, "bank angle")
    require(Q(3, 25)*exponential(Q(".67")*hi) < 1, "high slit")
    require(lo**2/6 > Q(14, 11)**2 and lo/4 + 3*(lo/4)**3/6 > 1, "upper arc")

    # Equation (2). Bound V from above and both arctangents from below.
    h = Q(3, 25)
    b2 = (1-h)**2/h
    u = 1/(1+b2)
    unit = 10**16
    v = (1-u)*Q(1+isqrt(int(b2*unit**2)), unit)
    require(v*v > (1-u)**2*b2, "pole height")

    def angle(x):
        return lo/4 + series((x-1)/(x+1))[0]

    banks = 1-(angle((3+u)/v)+angle((Q(7, 3)-u)/v))/hi
    require(banks < Q(".44481"), "combined bank probability")

    x = Q(".503")
    require(8*hi/50 < x and 1-x*x/6 > Q(".957"), "sine")
    require(Q(1, 2)+x*x/(24*(1-x*x/30)) < Q(".511"), "hyperbolic cosine")
    require(Q(".957") > 4*Q(".90")*Q(".511")**2, "Poisson derivative")
    require(Q("1.55")**2*(Q(".67")**2-Q(1, 64)) > 1
            and 4/Q(63, 64)**2 < Q("4.13"), "two corner majorants")
    k = Q(".58")*hi**2/(16*Q(".90"))
    require(k*Q("1.55")*Q(51, 50)**2 < Q(".8") and k*Q("4.13") < 2, "end prices")


def main():
    lo, hi = pi_bounds()
    weights()
    collar(lo)
    prices(lo, hi)
    require(Q(499, 500)*Q(74, 75) > Q(24, 25), "angular margin")
    print("PASS scalar estimates for angles, motion and split prices")


if __name__ == "__main__":
    main()
