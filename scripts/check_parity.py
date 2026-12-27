"""Certify the odd plateaus by a split chain, pruning and selected axes."""

from bisect import bisect_left
from fractions import Fraction
from functools import cache
from itertools import accumulate
from multiprocessing import Pool
from os import cpu_count
from pathlib import Path

from marked_boxes import (K, L, arb, approximate, axis, enclose, grow, insert_seed,
                          np, require, solve, tree, word)

SCALE = 10**18
LAST = 42
WORKERS = min(8, cpu_count() or 1)


def down(a):
    return int((a*SCALE).lower().floor().unique_fmpz())


def up(a):
    return int((a*SCALE).upper().ceil().unique_fmpz())


def midpoint(a, b):
    return Fraction(a.numerator+b.numerator, a.denominator+b.denominator)


def chain_step(job):
    v, sample = job
    b = enclose(word(v), sample, None, None, 120)
    z = (b.t/3).log()/2
    return down(z), up(z)


def chain():
    """Independently check all prefixes, including those used only for screening."""
    nodes, cases = [], []
    v = [Fraction(0), Fraction(1)]
    for text in Path(__file__).with_name("split_chain.txt").read_text().split():
        q = Fraction(text)
        i = bisect_left(v, q)-1
        require(0 <= i < len(v)-1 and midpoint(v[i], v[i+1]) == q, "split order")
        nodes.append(q)
        v.insert(i+1, q)
        if len(v) == 3:
            seed, t = np.array([1., .25, -1.]), 9.5
        else:
            x, _, t = cases[-1][1]
            seed = insert_seed(x, i, 0)
        sample = approximate(word(v), seed, t, None, False)
        cases.append((tuple(v), sample))
    # Descending size schedules the expensive solves first.
    with Pool(WORKERS) as pool:
        levels = [(0, 0)]+pool.map(chain_step, cases[::-1], chunksize=1)[::-1]
    w = {v: levels[i+1][1] - levels[i][0] for i, v in enumerate(nodes)}
    require(len(w) == len(nodes) and min(w.values()) > 0, "positive charges")
    print(f"PASS {len(w)} split charges", flush=True)
    return nodes, w, levels


def check_outside(w, scale, p, target, m):
    """Maximize charge minus p per node with a flag for an unlisted split."""
    def visit(a, b):
        v = midpoint(a, b)
        q, r = a.denominator, b.denominator
        den = q*r*(q+r)**2
        if v not in w and 8*scale < den*p:
            # All descendants have negative adjusted price as well.
            return 0, -p+(8*scale+den-1)//den
        x, u = visit(a, v)
        y, z = visit(v, b)
        if v not in w:
            h = (b-a)/2
            c = min(8, (1/(a-h)+1/(1-b-h))/2) if a and b < 1 else 8
            cost = -(-scale*c//den)
            return 0, cost-p+max(x, u)+max(y, z)
        price = w[v]-p
        return max(0, price+x+y), price+max(x+z, u+y, u+z)
    _, outside = visit(Fraction(0), Fraction(1))
    require(outside < target-p*m, f"tail check failed at m={m}")
    return target-p*m-outside


def candidates(w, m, target):
    """All m-element ideals whose additive bound reaches the cutoff."""
    keys = sorted(w, key=w.get, reverse=True)
    sums = list(accumulate((w[q] for q in keys), initial=0))
    root = Fraction(0), Fraction(1)
    parents = {}

    def label(a, b, parent):
        q = midpoint(a, b)
        if q in w:
            parents[q] = parent
            label(a, q, q)
            label(q, b, q)
    label(*root, None)
    require(len(parents) == len(w), "chain coverage")

    chosen = set()

    def rec(i, k, residual):
        if k == 0:
            if residual <= 0 and all(parents[q] in chosen or parents[q] is None for q in chosen):
                yield tuple(sorted((*root, *chosen)))
            return
        for j in range(i, len(keys)-k+1):
            if sums[j+k]-sums[j] < residual:
                break
            q = keys[j]
            chosen.add(q)
            yield from rec(j+1, k-1, residual-w[q])
            chosen.remove(q)
    yield from rec(0, m, target)


def values(w, x, t, color):
    a = t.sqrt()
    return [z for (c, j), y in zip(w, x) if c == color
            for z in [(y/a).atan()]*j]


def directional(w, b, base, prune):
    # Entries are in decreasing segment order.
    dirs = {}
    full = {c: sum(values(w, b.x, b.t, c)) for c in (K, L)}
    top = {c: values(w, b.x, base, c) for c in (K, L)}
    for i, (_, mult) in enumerate(w):
        if mult != 1:
            continue
        old, box = prune(i)
        prior = {c: values(old, box.x, base, c) for c in (K, L)}
        for side in (1, -1):
            j = i-1 if side == 1 else i
            extra = (box.x[j]/base.sqrt()).atan()
            bounds = []
            for c in (K, L):
                start = sum(h for color, h in old[:j] if color == c)
                end = [*prior[c][:start], extra, *prior[c][start:]]
                require(len(end) == len(top[c]), "pruned list")
                val = sum((side*a).max(side*e) for a, e in zip(top[c], end)) - side*full[c]
                bounds.append(val.upper())
            dirs[side, i] = min(bounds)
    return dirs, full[K]


def phase(v, b, prev, boxes):
    w = word(v)
    base = prev.t
    def prune(i):
        old = v[:i]+v[i+1:]
        if old not in boxes:
            x, t = b.sample()
            boxes[old] = solve(word(old), np.delete(x, i), t)
        return word(old), boxes[old]

    dirs, k_angle = directional(w, b, base, prune)
    goal = (1/b.t.sqrt()).atan()
    used = set()
    while True:
        a, z = (max((k for k in dirs if k[0] == sign), key=dirs.get)
                for sign in (1, -1))
        width = dirs[a]+dirs[z]
        if width < goal:
            return len(used), up(width/goal)
        for key in (a, z):
            if key in used:
                continue
            side, i = key
            j = i+side
            count = 1 if side == 1 else w[j][1]-1
            try:
                split, axis_box = axis(w, b, j, count, base)
            except ValueError:
                continue
            total = sum(values(split, axis_box.x, base, K))
            dirs[key] = (side*(total-k_angle)).upper()
            used.add(key)
            break
        else:
            raise ValueError(f"phase range at {v}: {width} against {goal}")


def level(job):
    m, nodes, w, levels = job
    v = [Fraction(0), Fraction(1)]
    b = None
    for q in nodes[:m]:
        i = bisect_left(v, q)-1
        v.insert(i+1, q)
        b = grow(tuple(v), b, i)
        if len(v) == m+1:
            previous = b
    winner = tuple(v)
    target = levels[m-1][0]
    a = previous.t.sqrt()
    margin = check_outside(w, up(arb.pi()*(a+1/a)), min(w[q] for q in nodes[:m-1]), target, m)
    count = above = axes = peak = winners = 0
    boxes = {}
    for v in candidates(w, m, target):
        count += 1
        if v == winner:
            current = b
            winners += 1
        else:
            current = tree(v, winner, b)
            require(current.t < b.t, f"winner at m={m}")
        if current.t < previous.t:
            continue
        require(current.t > previous.t, "separation from preceding tree")
        above += 1
        n, ratio = phase(v, current, previous, boxes)
        axes += n
        peak = max(peak, ratio)
    require(winners == 1 and above > 0, "prefix among survivors")
    delta = (b.t/(1+b.t)).sqrt()
    require(up(delta) == down(delta)+1, "threshold bin")
    result = (m, count, above, len(boxes), axes, (peak+10**14-1)//10**14,
              down(delta), margin)
    print("level", *result, flush=True)
    return result


def main():
    nodes, w, levels = chain()
    jobs = [(m, nodes, w, levels) for m in range(LAST, 9, -1)]
    with Pool(WORKERS) as pool:
        rows = pool.map(level, jobs, chunksize=1)
    reference = rows[-1]
    require(reference[2] == 20 and reference[6] == 981487741414310630, "21/22 cross-check")
    print("PASS m=10 to", LAST, "with totals", *(sum(r[i] for r in rows) for i in range(1, 5)))


if __name__ == "__main__":
    main()
