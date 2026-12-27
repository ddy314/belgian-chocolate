"""Replay the mark-displacement proof of the six odd plateaus from 9 to 19."""

from fractions import Fraction
from functools import cache

from check_twenty_one import (E, K, L, center, corrected, enumerate_levels, initial,
                              refinement, require, tree_center, vertex)

USE_K = {(5, 5), (5, 8), (5, 6), (7, 74), (7, 63), (7, 62), (8, 193), (8, 190),
         (9, 780), (10, 2296)}
PAIRS = {
    (5, 5, -1): [(0, 3, range(960, 439, -40))],
    (7, 61, 1): [(7, 2, [-640, -440])],
    (9, 617, 1): [(4, 9, [-70])],
    (10, 2305, 1): [(1, 3, [855, 890, 920]), (5, 10, [-85, 5, 100])],
    (10, 2305, -1): [(3, 5, [601, 548])],
}


def slot(word, q, sign):
    k = q if word[q][1] > 1 else q+sign
    j = word[k][1]
    require(j > 1, "designated gap")
    return k, 1 if sign > 0 else j-1


def index(q, slots, sign):
    return q+sum(k < q or (k == q and sign < 0) for k, count in slots)


def edge(word, points, t2, q, w, sign, target):
    """Pin one target on a two-slot edge and return the other signed mark."""
    slots = (slot(word, q, sign), slot(word, w, sign))
    require(slots[0][0] != slots[1][0], "two different runs")
    split = list(word)
    for i, count in sorted(slots, reverse=True):
        color, total = word[i]
        split[i:i+1] = [(color, count), (color, total-count)]

    # Recover matching coordinates by duplicating the other, closed gap.
    def expand(side):
        a = list(points(slots[side]))
        k = slots[1-side][0]+int(slots[side][0] < slots[1-side][0])
        a.insert(k, a[k])
        return a

    left, right = expand(0), expand(1)
    i = index(q, slots, sign)
    j = index(w, slots, sign)
    lam = Fraction(target-left[i], right[i]-left[i])
    require(0 < lam < 1, "interior sample")
    seed = [x+int(lam*(y-x)) for x, y in zip(left, right)]
    free = [k for k in range(1, len(split)-1) if k != i]
    z, _, _ = center(split, seed, t2, free, lower=16)
    require(z[i] == target, "pinned value")
    return sign*z[j]


def compare(m, row, word, seed, old, previous):
    color = K if (m, row) in USE_K else L
    ear = refinement(old, word)
    counts = [0, 0, 0]

    @cache
    def points(selected):
        _, x, bound = vertex(word, seed, selected, ear, previous, lower=16, previous=old)
        counts[int(bound == 0)] += 1
        return x

    total = 0
    for sign in (1, -1):
        marks = {}
        for q, (c, _) in enumerate(word):
            if c != color:
                continue
            if q == (0 if sign > 0 else m):
                marks[q] = E
            else:
                k = slot(word, q, sign)
                marks[q] = sign*points(k)[index(q, [k], sign)]
        for q, w, steps in PAIRS.get((m, row, sign), []):
            require(abs(q-w) > 1, "nonadjacent runs")
            u, v = marks.pop(q), marks.pop(w)
            bounds = []
            last = -2*E
            for step in steps:
                target = step*(E//1000)
                require(sign*target > last, "sample order")
                last = sign*target
                bounds.append(last+v)
                v = edge(word, points, previous[1], q, w, sign, target)
                counts[2] += 1
            total += max(*bounds, u+v)
        total += sum(marks.values())
    require(48*(total+E//10**32) < 47*E, "mark displacement")
    return (*counts, -(-10000*total//E))


def main():
    rows = []
    for m, centers, scores in enumerate_levels(10):
        if m < 4:
            continue
        cases = list(centers)
        floor, index = scores[0]
        winner = corrected(cases[index])
        if m > 4:
            require(all(abs(f-old_floor) > 201 for f, i in scores), "level separation")
            cases_above = [i for f, i in scores if f < old_floor]
            local = [compare(m, i, corrected(cases[i]), initial(centers[cases[i]]),
                             old, previous) for i in cases_above]
            rows.extend(local)
            ordinary, ears, samples, peaks = zip(*local)
            print("level", m, sum(ordinary), sum(ears), sum(samples), *peaks, flush=True)
        if m < 10:
            previous = tree_center(winner, centers[cases[index]], floor, lower=16)
            old, old_floor = winner, floor
    ordinary, ears, samples, peaks = zip(*rows)
    totals = len(rows), sum(ordinary), sum(ears), sum(samples), max(peaks)
    require(totals == (52, 143, 51, 25, 9732), "displacement summary")
    print("PASS odd caps 9 through 19", *totals)


if __name__ == "__main__":
    main()
