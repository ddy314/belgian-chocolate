"""Certify the plateau at cap 21 and the winning ordered tree at cap 22."""

from fractions import Fraction
from itertools import combinations_with_replacement

from tree_centers import D_SCALE, H, K, L, N, enumerate_levels, inverse_bound, require, solve

E = 10**80
WINNER = ((K, 5), (L, 1), (H, 2), (L, 2), (H, 4), (L, 1),
          (K, 3), (H, 2), (K, 2), (H, 2), (K, 1), (L, 8))


def corrected(tree):
    return ((K, tree[0][1] + 1),) + tree[1:-1] + ((L, tree[-1][1] + 2),)


def initial(a):
    return (E,) + tuple(E * (x - N) // (x + N) for x in a) + (-E,)


def coefficients(roots):
    """Descending powers in the scaled coordinate X = E t."""
    out = [1]
    for x in roots:
        out = [1] + [v - x * u for u, v in zip(out, out[1:])] + [-x * out[-1]]
    return out


def divide(poly, root):
    out = [poly[0]]
    for v in poly[1:-1]:
        out.append(v + root * out[-1])
    require(poly[-1] + root * out[-1] == 0, "linear division")
    return out


def system(word, points, p, t2, free, vary):
    """Return floor(E J), floor(E f) for the unscaled coefficient system.

    The stored positions, p and T are integers representing E times their
    actual values. Vary T only on the unsplit tree.
    """
    groups = [[], [], []]
    for (color, j), x in zip(word, points):
        groups[color].extend([x] * j)
    zeros, ones, poles = map(coefficients, groups)
    size = len(zeros)
    require(len(poles) == size + 1 and len(ones) == size - 1, "list sizes")
    other = [a + E * t2 * b for a, b in zip(ones + [0, 0], [0, 0] + ones)]
    f = [a - p * b - c for a, b, c in zip(poles[1:], zeros, other[1:])]
    columns = []
    for i in free:
        color, mult = word[i]
        x = points[i]
        if color == K:
            col = [0] + [p * mult * v for v in divide(zeros, x)]
        elif color == H:
            col = [mult * v for v in divide(other, x)]
        else:
            col = [-mult * v for v in divide(poles, x)]
        columns.append(col)
    columns.append([-v for v in zeros])
    if vary:
        columns.append([0] + [-E * v for v in ones])
    require(len(columns) == size and all(len(col) == size for col in columns),
            "square system")
    weights = [E**j for j in range(size)]
    mat = [[v * E // w for v in row] for row, w in zip(zip(*columns), weights)]
    return mat, [[v // w] for v, w in zip(f, weights)]


def center(word, seed, t2, free, *, vary=False, damp=False, lower=25):
    """Try one starting point. Only the final tests certify the result."""
    p = sum(x * j * ((c == H) - (c == L)) for x, (c, j) in zip(seed, word))
    points = list(seed)
    for _ in range(71 if damp else 17):
        mat, rhs = system(word, points, p, t2, free, vary)
        if max(abs(x) for x, in rhs) < 10**13:
            break
        sol, d = solve(mat, rhs)
        diff = [(-E * x) // d for x, in sol]
        if damp:
            speeds = dict(zip(free, diff))
            gaps = [(x - y, speeds.get(i + 1, 0) - speeds.get(i, 0))
                    for i, (x, y) in enumerate(zip(points, points[1:]))]
            ratio = min((Fraction(7 * g, 10 * h) for g, h in gaps if h > 0), default=1)
            if ratio < 1:
                diff = [int(y * ratio) for y in diff]
        for i, dx in zip(free, diff):
            points[i] += dx
        p += diff[len(free)]
        if vary:
            t2 += diff[-1]
        require(max(map(abs, points)) <= 10 * E, "diverging iteration")
    else:
        raise ValueError("iteration limit")

    require(min(x - y for x, y in zip(points, points[1:])) > 10**60, "strict order")
    require(E // 2 < p < 20 * E and lower * E + 10**60 < t2 < 27 * E - 10**60, "p and T")
    require(points[0] < E - 10**60 if 0 in free else points[0] == E, "right end")
    require(points[-1] > -E + 10**60 if len(points) - 1 in free else points[-1] == -E,
            "left end")
    bound = inverse_bound(mat, E, 10**6)
    return tuple(points), t2, bound


def refinement(old, word):
    for a in range(len(old) - 1):
        (c, j), (b, h) = old[a:a + 2]
        trio = ((c, j + 1), (3 - c - b, 1), (b, h + 1))
        if old[:a] + trio + old[a + 2:] == word:
            return a
    return None


def slots(word):
    yield 0, 0
    for i, (_, j) in enumerate(word):
        for count in range(1, j):
            yield i, count
    yield len(word) - 1, word[-1][1]


def split_seed(word, pt, i, count, frac):
    color, j = word[i]
    split = word[:i] + ((color, count), (color, j - count)) + word[i + 1:]
    left = right = pt[i]
    if i == len(word) - 1 or (i != 0 and (count == 1) == (frac > 0)):
        left += int((pt[i - 1] - pt[i]) * abs(frac))
    else:
        right -= int((pt[i] - pt[i + 1]) * abs(frac))
    return split, pt[:i] + (left, right) + pt[i + 1:]


def roots(word, positions, color):
    return [x for (c, j), x in zip(word, positions) if c == color for _ in range(j)]


def vertex(word, pt, slot, ear, old_solution, *, lower=25, previous=None):
    if previous is None:
        previous = OLD
    op, t2, _ = old_solution
    i, count = slot
    if count in (0, word[i][1]):
        # A single end loss leaves all marks of that run together.
        free = range(0, len(word) - 1) if i == 0 else range(1, len(word))
        coords, _, bound = center(word, pt, t2, free, lower=lower)
        return word, coords, bound

    if ear is not None and slot in ((ear, word[ear][1] - 1), (ear + 2, 1)):
        # Both additional groups lie at the opposite old vertex.
        split, _ = split_seed(word, pt, i, count, Fraction(1, 2))
        y = op[ear + 1 if i == ear else ear]
        coords = op[:ear + 1] + (y, y) + op[ear + 1:]
        for color in (K, H, L):
            require(roots(split, coords, color) == sorted(roots(previous, op, color) + [y], reverse=True),
                    "unreduced ear identity")
        return split, coords, 0

    guesses = [Fraction(1, j) for j in (2, 4, 8, 16, 32, 10)] + [Fraction(3, 4)]
    for damp, fractions in ((False, guesses), (True, [Fraction(1, 3)])):
        for sign in (1, -1):
            for frac in fractions:
                split, seed = split_seed(word, pt, i, count, sign * frac)
                try:
                    coords, _, bound = center(split, seed, t2, range(1, len(word)),
                                              damp=damp, lower=lower)
                except (ValueError, StopIteration):
                    continue
                return split, coords, bound
    raise ValueError(f"no certified vertex for {word}, slot {slot}")


def angle(word, points, t2):
    """Represent R(i sqrt(T)) as (a + i sqrt(T) b) / E^12."""
    a, b = 1, 0
    for (c, j), x in zip(word, points):
        if c == L:
            for _ in range(j):
                a, b = -x * a - t2 * b, E * a - x * b
    return a, b


def compare(word, seed, old_solution):
    ear = refinement(OLD, word)
    values, bounds = [], []
    for slot in slots(word):
        split, coords, bound = vertex(word, seed, slot, ear, old_solution)
        values.append(angle(split, coords, old_solution[1]))
        bounds.append(bound)
    require(len(values) == 23 and bounds.count(0) == (2 if ear is not None else 0),
            "slot coverage")
    maximum = 0
    for (a, b), (c, d) in combinations_with_replacement(values, 2):
        dot = E * a * c + old_solution[1] * b * d
        cross = E * abs(b * c - a * d)
        require(dot - 27 * cross > 10**16 * E**25, "phase margin")
        maximum = max(maximum, (270000 * cross + dot - 1) // dot)
    return maximum, bounds.count(0), max(bounds)


OLD = ((K, 5), (L, 1), (H, 2), (L, 2), (H, 3), (K, 2), (H, 2), (K, 2),
       (H, 2), (K, 1), (L, 8))


def tree_center(word, seed, floor, *, lower=25):
    return center(word, initial(seed), 4 * E * D_SCALE // floor - E,
                  range(1, len(word) - 1), vary=True, lower=lower)


def main():
    for m, centers, scores in enumerate_levels(11):
        if m == 10:
            old_floor, old_index = scores[0]
            tree = list(centers)[old_index]
            require(corrected(tree) == OLD, "preceding winner")
            old_solution = tree_center(OLD, centers[tree], old_floor)
    cases = list(centers)
    floor, winner = scores[0]
    require(corrected(cases[winner]) == WINNER, "next even winner")
    _, height, _ = tree_center(WINNER, centers[cases[winner]], floor)
    lower = 98148774141431063097
    for sign, bound in ((-1, lower), (1, lower + 1)):
        t2 = height + sign * 10**25
        require(sign * (bound**2 * (t2 + E) - 10**40 * t2) > 0, "cap 22 bracket")
    require(all(abs(f - old_floor) > 201 for f, _ in scores), "strict screening")
    candidates = [i for f, i in scores if f < old_floor]
    require(len(candidates) == 20, "challengers")
    print(f"Last in {scores[19]}, preceding {old_floor}, first out {scores[20]}")
    totals = [compare(corrected(cases[i]), initial(centers[cases[i]]), old_solution)
              for i in candidates]
    margins, ears, norms = zip(*totals)
    require(sum(ears) == 20 and max(margins) == 6087, "phase summary")
    print("Challengers", *candidates)
    print("Phase ceilings", *margins)
    print(f"PASS caps 21 and 22, 16796 trees, 440 ordinary vertices, "
          f"20 ear limits, maximum inverse ceiling {max(norms)}")


if __name__ == "__main__":
    main()
