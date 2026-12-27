"""Rational upper charges for a terminal split at a high level."""

from fractions import Fraction
from flint import acb, arb, ctx


def require(test, message):
    if not test:
        raise ValueError(message)


def ball(x):
    return arb(x.numerator) / x.denominator


def density(z):
    """Analytic continuation of the comparison flux and its derivative."""
    pi = arb.pi()
    k = arb(14) / 11
    h = arb(3) / 25
    b = (1-h) / h.sqrt()
    u = 1 / (1+b*b)
    v = b*(1-u)
    # The point in the comparison half-plane is -u+iv.
    w = pi*z/2
    s, c = w.sin(), w.cos()
    a = k*k-1
    d = (1+a*s*s).sqrt()
    ok = d.is_finite() and d.real > 0
    t = -2*c/d
    dt = pi*k*k*s/(d**3)
    ddt = pi*pi*k*k*c*(1-2*a*s*s)/(2*d**5)
    q = t + 1/(t-1)
    slope = 1 - 1/(t-1)**2
    dq = dt*slope
    ddq = ddt*slope + 2*dt*dt/(t-1)**3
    den = (q+u)**2 + v*v
    value = (2*v/pi)*dq/den
    derivative = (2*v/pi)*(ddq/den-2*(q+u)*(dq/den)**2)
    require(ok and value.is_finite() and derivative.is_finite(), "flux continuation")
    return value, derivative


def comparison():
    """Upper bound on the combined bank probability at radial tip 3/25."""
    h = arb(3) / 25
    b = (1-h)/h.sqrt()
    u = 1/(1+b*b)
    v = b*(1-u)
    banks = 1-(((3+u)/v).atan()+((arb(7)/3-u)/v).atan())/arb.pi()
    require(banks < arb(44481)/100000, "tip bound")
    require((arb.pi()*445/1000).cot() < arb(175)/1000, "bank angle")
    require(-h.log()/arb.pi() > arb(67)/100, "slit height")
    require(arb(22) > arb.pi()*(arb(34)/5+arb(5)/34), "height factor")
    return banks


def mediant(a, b):
    return Fraction(a.numerator+b.numerator, a.denominator+b.denominator)


def children(a, b):
    v = mediant(a, b)
    return (a, v), (v, b)


def price(a, b):
    q, r = a.denominator, b.denominator
    den = q*r*(q+r)**2
    if q*r < 50:
        return Fraction(8, den)
    if not a or b == 1:
        return Fraction(4, 5*den) if not a else Fraction(2, den)
    radius = (b-a)/2
    center = (a+b)/2
    t = min(center, 1-center)
    # Differentiate in the disk by enclosing a containing rectangle.
    u, h = ball(center), ball(radius)
    p = density(acb(u))[0].real
    region = acb(arb(u, h), arb(0, h))
    require(region.real.contains(ball(a)) and region.real.contains(ball(b))
            and region.imag.contains(h) and region.imag.contains(-h), "flux rectangle")
    d = abs(density(region)[1]).upper()
    require(p > 0 and d > 0, "positive flux bounds")
    w = ball(radius**2/(t**2-radius**2))
    M = p+2*h*d+w*(p+h*d)
    # The exact difference of half-plane capacities.
    pi = arb.pi()
    beta = arb(min(q, r))/(q+r)
    lam = pi*beta*(1-beta)
    fraction = arb(1)/4-lam**2*(arb(1)/6+(pi*beta).cot()**2/4)
    factor = fraction/(beta*(1-beta))
    gradient = (pi*ball(a-radius)/2).cot()+(pi*ball(b+radius)/2).tan()
    charge = (arb(29)/50)*pi*M*gradient*factor/2
    require(charge.is_finite() and charge > 0, "positive price")
    unit = 10**6
    value = int((charge*unit).upper().ceil().unique_fmpz())
    return Fraction(min(8*unit, value), den*unit)


def allowed_sizes(limit):
    """First possible m for each split or any of its descendants, up to limit."""
    table = {}
    todo = [(Fraction(0), Fraction(1), False)]
    while todo:
        a, b, ready = todo.pop()
        q, r = a.denominator, b.denominator
        if q*r*(q+r)**2 >= 8*22*260*(limit+2):
            continue
        v = mediant(a, b)
        if not ready:
            todo.append((a, b, True))
            todo.extend((l, r, False) for l, r in children(a, b))
            continue
        first = 1 // (22*260*price(a, b))-1
        for l, r in children(a, b):
            first = min(first, table.get(mediant(l, r), limit+1))
        if first <= limit:
            table[v] = first
    return table


def count_tail():
    """Certify all m from 2400 to 119999. Return the remaining finite universe."""
    comparison()
    start, limit = 2400, 119999
    require(2*arb.pi()**2*22*260 < limit-1, "infinite tail")
    table = allowed_sizes(limit)
    counts = [0]*(limit+1)
    for first in table.values():
        counts[max(0, first)] += 1
    size = sum(counts[:start])
    margin = start
    for m in range(start, limit+1):
        size += counts[m]
        margin = min(margin, m-size)
    require(margin == 11, "counting bound")
    universe = {v for v, first in table.items() if first <= start}
    require(len(universe) == 2389, "universe size")
    print(f"PASS count {start}..{limit}, minimum spare {margin}, "
          f"universe {len(universe)}, analytic tail from {limit+1}", flush=True)
    return universe


if __name__ == "__main__":
    ctx.prec = 128
    count_tail()
