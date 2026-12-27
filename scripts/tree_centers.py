"""Generate and certify ordered even trees using the second test of L-TREE-BOX."""

from functools import cache
from itertools import accumulate
from math import comb, prod
from multiprocessing import Pool
from os import cpu_count

K, H, L = range(3)
N = 10**40  # root coordinates
S = 10**29  # Jacobian and update right-hand side
D_SCALE = 10**14


def require(condition, why):
    if not condition:
        raise ValueError(why)


@cache
def trees(m, a=K, b=L):
    """Uncorrected (color, incidence) words in Catalan order."""
    if m == 1:
        return [((a, 0), (b, 0))]
    c = 3 - a - b
    words = []
    for i in range(1, m):
        for left in trees(i, a, c):
            for right in trees(m - i, c, b):
                base = ((a, left[0][1] + 1),)
                joint = ((c, left[-1][1] + right[0][1] + 1),)
                end = ((b, right[-1][1] + 1),)
                words.append(base + left[1:-1] + joint + right[1:-1] + end)
    return words


def initial_center(tree, previous):
    if len(tree) == 3:
        return (8 * N // 5,)
    ears = (i for i in range(1, len(tree) - 1) if tree[i][1] == 1)
    i = max(ears, key=lambda j: tree[j - 1][1] + tree[j + 1][1])
    (a, j), (b, k) = tree[i - 1], tree[i + 1]
    parent = tree[:i - 1] + ((a, j - 1), (b, k - 1)) + tree[i + 2:]
    z = previous[parent]
    if i == 1:
        x = 3 * z[0] // 2
        # The final fan at eleven leaves needs a closer initial point.
        if len(tree) == 12 and tree[0][1] == 10:
            x = 4 * x // 5
    elif i == len(z) + 1:
        x = 2 * z[-1] // 3
    else:
        x = (z[i - 2] + z[i - 1]) // 2
    return z[:i - 1] + (x,) + z[i - 1:]


def solve(mat, rhs):
    """Integer elimination with a common positive denominator for the result."""
    n = len(mat)
    a = [row + values for row, values in zip(mat, rhs)]
    d = 1
    for i in range(n - 1):
        if not a[i][i]:
            j = next(j for j in range(i + 1, n) if a[j][i])
            a[i], a[j] = a[j], a[i]
        pivot = a[i][i]
        tail = a[i][i + 1:]
        for j in range(i + 1, n):
            row = a[j]
            x = row[i]
            row[i + 1:] = [(y * pivot - z * x) // d
                            for y, z in zip(row[i + 1:], tail)]
        d = pivot
    d = abs(a[-1][n - 1])
    require(d, "singular system")
    for i in reversed(range(n)):
        row = a[i]
        tail = [x * d for x in row[n:]]
        for j in range(i + 1, n):
            tail = [x - row[j] * y for x, y in zip(tail, a[j][n:])]
        row[n:] = [x // row[i] for x in tail]
    return [row[n:] for row in a], d


def inverse_bound(mat, scale, bound):
    """Check the inverse by exact multiplication, independently of elimination."""
    n = len(mat)
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    inverse, d = solve(mat, identity)
    for i, row in enumerate(inverse):
        for j, col in enumerate(zip(*mat)):
            require(sum(x * y for x, y in zip(row, col)) == d * (i == j),
                    "inverse identity")
    norm = scale * max(sum(map(abs, row)) for row in inverse)
    require(norm < bound * d, "inverse norm")
    return (norm + d - 1) // d


def equations(tree, a):
    """Evaluate the signed vertex ratios and floor S times the log Jacobian.

    The numbers a[i] represent N times A[i]. All common denominators below
    are products of integers. Only the matrix and update vector are rounded.
    """
    word = tree[1:-1]
    q = tree[-1][1] + 2
    gaps = [x - y for x, y in zip(a, a[1:] + (0,))]
    require(min(gaps) > 0, "positive gaps")
    h0 = k0 = 1
    dn, dd = N**q, N**2
    for x, (c, j) in zip(a, word):
        if c == K:
            k0 *= x**j
        elif c == H:
            h0 *= x**j
            dd *= (x + N)**j
        else:
            dn *= (x + N)**j
    # D = dn/dd. Derivatives of log k and log D in the scaled coordinates.
    base = prod(a) * prod(x + N for x in a)
    dk = [((c == H) - (c == K)) * j * (base // x)
          for x, (c, j) in zip(a, word)]
    dl = [((c == L) - (c == H)) * j * (base // (x + N))
          for x, (c, j) in zip(a, word)]
    mat, rhs = [], []
    small = True
    for i, (x, (c, _)) in enumerate(zip(a, word)):
        # Exponents of the three signed terms in R_i, with colors K,H,L.
        k, h, l = ((0, 1, -1), (-1, 0, 1), (1, -1, 0))[c]
        weights = (k, h, l)
        qn = (x + N)**2 * dd - dn * x * N
        require(qn > 0, "positive quadratic")
        terms = [-N * (x + N) * h0 * dd, qn * k0, -(-x)**q * k0 * dd]
        scale = 1
        for y, (letter, j) in zip(a, word):
            if letter != c:
                terms[letter] *= (y - x)**j
                scale *= y - x
        u, v = -terms[(c + 1) % 3], terms[(c - 1) % 3]
        require(u * v > 0, "positive vertex ratio")
        small &= abs(u - v) * 10**22 <= abs(v)
        rhs.append([(-2 * S * (u - v)) // (u + v)])

        # First differentiate all factors A_j - A_i. Then include k, D,
        # the explicit quadratic and the two endpoint factors.
        den = base * scale * qn
        num = [0] * len(a)
        for j, (y, (letter, mult)) in enumerate(zip(a, word)):
            if letter != c:
                num[j] = weights[letter] * mult * (scale // (y - x))
        num[i] = -sum(num)
        bq = base * qn
        d0, d1 = k * scale * qn, -h * dn * x * N * scale
        row = [p * bq + d0 * r + d1 * s for p, r, s in zip(num, dk, dl)]
        row[i] += k * (den // (x + N)) + l * q * (den // x)
        row[i] += h * (2 * (x + N) * dd - dn * N) * base * scale
        # A relative change of gap j affects exactly positions 0 through j.
        mat.append([S * dx * g // den for dx, g in zip(accumulate(row), gaps)])
    return dn, dd, gaps, mat, rhs, small


def certify_center(job):
    tree, a = job
    for step in range(65):
        dn, dd, gaps, mat, rhs, small = equations(tree, a)
        if small:
            require(0 < 100 * dn < 39 * dd, "D range")
            bound = inverse_bound(mat, S, 1900)
            return a, D_SCALE * dn // dd, bound, step
        h, d = solve(mat, rhs)
        scale = max(d, 2 * max(abs(v) for v, in h))
        updated = [g * (scale + v) // scale for g, (v,) in zip(gaps, h)]
        a = tuple(accumulate(reversed(updated)))[::-1]
    raise ValueError(f"no certified center for {tree}")


def enumerate_levels(through):
    """Yield a full certified level and its sorted (floor, index) pairs."""
    require(2 <= through <= 11, "supported leaf count")
    previous = {}
    with Pool(min(8, cpu_count() or 1)) as pool:
        for m in range(2, through + 1):
            cases = trees(m)
            require(len(cases) == len(set(cases)) == comb(2 * m - 2, m - 1) // m,
                    "Catalan coverage")
            jobs = ((t, initial_center(t, previous)) for t in cases)
            centers, scores, steps, bounds = {}, [], [], []
            for i, (a, f, b, count) in enumerate(pool.imap(certify_center, jobs, chunksize=16)):
                centers[cases[i]] = a
                scores.append((f, i))
                steps.append(count)
                bounds.append(b)
            scores.sort()
            require(len(scores) == len(cases), "complete level")
            if len(scores) > 1:
                require(scores[0][0] + 201 < scores[1][0], "winner separation")
            print(f"{m} leaves, {len(cases)} trees, best {scores[0]}, "
                  f"max inverse ceiling {max(bounds)}, updates {sum(steps)}", flush=True)
            yield m, centers, scores
            previous = centers
