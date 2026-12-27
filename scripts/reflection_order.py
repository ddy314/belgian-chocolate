"""Test all integral circle comparisons on the actual winning sets."""

from collections import defaultdict
from fractions import Fraction

from height_boxes import bits, require


def exterior_splits(v):
    """Partners of a split v on the inside of an integral circle."""
    p, d = v.numerator, v.denominator
    q = pow(p, -1, d)
    r = d-q
    l, h = (p*q-1)//d, (p*r+1)//d
    require(q*h-r*l == 1 and l+h == p, "Farey parents")
    # Both parents must be in one of the two half intervals of length
    # 1/c between the center and the axis. The center itself is excluded.
    for c in range(3, q*r):
        for a in (c*l//q, (c*h+r-1)//r):
            if not (0 < a < c and (a*a-1) % c == 0):
                continue
            x, y = c*l-a*q, c*h-a*r
            if x*y <= 0 or abs(x) > q or abs(y) > r:
                continue
            b = (a*a-1)//c
            left, right = Fraction(a*h-b*r, y), Fraction(a*l-b*q, x)
            if 0 <= left < right <= 1:
                yield Fraction(a*p-b*d, x+y)


def check_order(fractions, winners):
    """Record the complete set of counts at which each split occurs."""
    seen = defaultdict(int)
    start = {}
    old = 0
    for k, mask in enumerate(winners):
        for j in bits(mask & ~old):
            start[j] = k
        for j in bits(old & ~mask):
            seen[fractions[j]] |= (1 << k)-(1 << start.pop(j))
        old = mask
    for j, k in start.items():
        seen[fractions[j]] |= (1 << len(winners))-(1 << k)
    count = 0
    for v, sizes in seen.items():
        for other in exterior_splits(v):
            require(sizes & ~seen.get(other, 0) == 0, f"circle comparison {v} to {other}")
            count += 1
    print("integral reflections", len(winners), len(seen), count, flush=True)
