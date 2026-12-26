"""Integer bounds for the two directions of each ear of a candidate tree."""

from dataclasses import dataclass
from functools import cmp_to_key

from height_boxes import bits, require, HEIGHT, POSITION

# Compare beta times each signed angle change with 12/25.
CUT = 12*POSITION//25


def ceiling(a, b):
    return -(-a//b)


@dataclass
class Range:
    m: int
    lo: int
    hi: int
    tau: int


class Budgets:
    """Necessary conditions on the vertices of a primitive odd winner."""

    def __init__(self, trees, heights):
        self.t = trees
        self.w = [0]*trees.n
        self.g = [a for a, b in heights]
        for i, v in enumerate(trees.seq):
            self.w[v] = heights[i+1][1]-heights[i][0]
            require(self.w[v] > 0, "positive charge")

    def extras(self, m, lo, hi):
        return m+2-lo.bit_count(), sorted(bits(hi ^ lo), key=self.w.__getitem__, reverse=True)

    def slack(self, m, tau):
        return tau-HEIGHT//(260*(m+2))

    def shrink(self, m, lo, hi):
        """Force high charges and remove vertices with excessive ancestral debt."""
        if lo & ~hi or not lo.bit_count() <= m+2 <= hi.bit_count():
            return None
        k, choices = self.extras(m, lo, hi)
        w = self.w
        tau = sum(w[j] for j in bits(lo))+sum(w[j] for j in choices[:k])-self.g[m-1]
        slack = self.slack(m, tau)
        if slack < 0:
            return None
        if k == 0:
            hi = lo
        elif k == len(choices):
            lo = hi
        else:
            next_lo, next_hi = lo, lo
            limit = w[choices[k-1]]
            for j in choices:
                if w[j] > w[choices[k]]+slack:
                    next_lo |= self.t.up[j]
                if w[j] < limit-slack:
                    continue
                debt = sum(max(0, limit-w[i]) for i in bits(self.t.up[j] & ~lo))
                if debt <= slack:
                    next_hi |= 1 << j
            if next_lo & ~next_hi or not next_lo.bit_count() <= m+2 <= next_hi.bit_count():
                return None
            lo, hi = next_lo, next_hi
        return Range(m, lo, hi, tau)

    def cases(self):
        return [r for m in range(43, len(self.t.seq)+1)
                if (r := self.shrink(m, self.t.ends, self.t.all)) is not None]


def joint(cases):
    lo, hi = cases[0].lo, 0
    for r in cases:
        lo &= r.lo
        hi |= r.hi
    return Range(max(r.m for r in cases), lo, hi, max(r.tau for r in cases))


class Angles:
    def __init__(self, budget, group, lookup):
        self.b = budget
        self.t = budget.t
        self.group = group
        self.get = lookup
        self.edges = [(e, s) for e in bits(group.hi ^ self.t.ends)
                      if not self.descendants(e) & group.lo for s in (1, -1)]
        self.corner = {}
        self.report = [0, 0, 0]  # accepted bounds, largest bound and maximum depth

    def descendants(self, e):
        return self.t.down[e] ^ (1 << e)

    def first(self, j, s):
        return (1 << j)-1 if s > 0 else self.t.all ^ ((1 << (j+1))-1)

    def extreme(self, r, j, s):
        return r.lo | (r.hi & self.first(j, s)) | self.t.up[j]

    def pruned(self, r, e, s):
        d = self.t.parents[e][::s][0]
        return self.extreme(r, d, s) & ~(1 << e)

    def masks(self):
        r = self.group
        return ({self.extreme(r, j, s) for j in bits(r.hi) for s in (1, -1)}
                | {self.pruned(r, e, s) for e, s in self.edges})

    def corners(self):
        r = self.group
        for j in bits(r.hi):
            a = self.get(self.extreme(r, j, -1))[j][0]
            b = self.get(self.extreme(r, j, 1))[j][1]
            require(-POSITION <= a <= b <= POSITION, "position bounds")
            self.corner[j] = a, b

    def record(self, value, depth):
        self.report[0] += 1
        self.report[1] = max(self.report[1], value)
        self.report[2] = max(self.report[2], depth)

    def bound(self, r, e, s, narrow):
        """Upper bound in position units. The signed order is B, E, D."""
        t = self.t
        d, b = t.parents[e][::s]
        low, high = int(s < 0), int(s > 0)
        z = s*self.get(self.pruned(r, e, s))[d][high]
        # A common corner suffices except on branches requiring a sharper test.
        lower = self.get(self.extreme(r, b, -s)) if narrow else self.corner
        h = s*lower[d][low]
        shift = z-h
        require(shift >= 0, "pruning direction")
        own = {t.color[i]: z-s*lower[i][low] for i in (d, e, b)}
        require(len(own) == 3 and min(own.values()) >= 0, "ear colors and positions")
        moves = {0: {}, 2: {}}
        front = (r.hi & (self.first(d, s) | (1 << d))) & ~t.ends
        for i in bits(front):
            c = t.color[i]
            if c == 1:
                continue
            a = s*self.corner[i][low]
            end = min(POSITION, s*self.corner[i][high]+shift)
            dist = max(0, a, -end)
            amount = shift
            if a > z:
                amount = min(shift, ceiling(6*r.tau*(POSITION**2-dist**2),
                                            5*HEIGHT*(a-z)))
            moves[c][i] = amount
        scale = ceiling((r.m+2)*r.tau*POSITION, HEIGHT)
        available = r.hi & ~t.down[e] & ~t.ends
        result = []
        for c in (0, 2):
            # Each triangle contributes exactly one incidence of each color.
            prices = {j: sum(moves[c].get(i, 0) for i in (*t.parents[j], j))
                      for j in bits(available)}
            amount = sum(prices.values())
            if narrow and scale+own[c]+amount >= CUT:
                amount = self.pack(r, prices)
            result.append(scale+own[c]+amount)
        return min(result)

    def pack(self, r, prices):
        """Include the entire best set, then allow fractional extra charges."""
        k, seq = self.b.extras(r.m, r.lo, r.hi)
        if not 0 < k < len(seq):
            return sum(prices.values())
        w = self.b.w
        p = (w[seq[k-1]]+w[seq[k]])//2
        best = r.lo | sum(1 << i for i in seq[:k])
        value = sum(f for i, f in prices.items() if best & (1 << i))
        rest = [(prices[i], p-w[i]) for i in seq[k:] if prices.get(i, 0)]
        rest.sort(key=cmp_to_key(lambda a, b: a[1]*b[0]-b[1]*a[0]))
        budget = self.b.slack(r.m, r.tau)
        for gain, cost in rest:
            if cost > budget:
                return value+ceiling(gain*budget, cost)
            budget -= cost
            value += gain
        return value

    def branch(self, m, e, s, lo, hi, depth):
        r = self.b.shrink(m, lo, hi)
        if r is None:
            return
        value = self.bound(r, e, s, True)
        if value < CUT:
            self.record(value, depth)
            return
        optional = r.hi ^ r.lo
        require(optional, f"unresolved direction at {m}, {self.t.values[e]}, {s}, {value}")
        d = self.t.parents[e][::s][0]
        x = min(bits(optional), key=lambda j: abs(self.t.values[j]-self.t.values[d]))
        self.branch(m, e, s, r.lo | self.t.up[x], r.hi, depth+1)
        self.branch(m, e, s, r.lo, r.hi & ~self.t.down[x], depth+1)

    def refine(self, r, e, s):
        if r.hi & (1 << e) and not self.descendants(e) & r.lo:
            self.branch(r.m, e, s, r.lo | self.t.up[e], r.hi & ~self.descendants(e), 1)
