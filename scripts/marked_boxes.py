"""Enclose three-fiber maps from signed ratios at distinct real marks.

NumPy provides guesses only. The final test uses real balls, including
the inverse bound, signs, ordering and the parameter of a one-gap map.
"""

from dataclasses import dataclass
from math import log
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"

from flint import arb, arb_mat, ctx
import numpy as np

ctx.prec = 192
K, H, L = 0, 1, 2
SIGN = ((0, 1, -1), (-1, 0, 1), (1, -1, 0))
SIGNS = np.array(SIGN, dtype=float)


def require(test, message):
    if not test:
        raise ValueError(message)


def word(vertices):
    """Count incidences by the neighboring denominator recurrence."""
    a = vertices
    require(a[0] == 0 and a[-1] == 1, "base interval")
    require(all(v.numerator*u.denominator - u.numerator*v.denominator == 1
                for u, v in zip(a, a[1:])), "adjacent Farey columns")
    data = []
    for i, v in enumerate(a):
        color = K if v.numerator % 2 == 0 else H if v.denominator % 2 == 0 else L
        if i == 0:
            j = a[1].denominator
        elif i + 1 == len(a):
            j = a[-2].denominator + 1
        else:
            j, rem = divmod(a[i-1].denominator + a[i+1].denominator, v.denominator)
            require(rem == 0 and j > 0, "incidence count")
        data.append((color, j))
    return tuple(data)


@dataclass
class Box:
    x: tuple
    p: arb
    t: arb  # squared height

    def sample(self):
        return np.array([float(v.mid()) for v in self.x]), float(self.t.mid())


def approximate(w, seed, t, skip, fixed):
    """Solve the log-ratio equations in ordinary floating point."""
    x = seed.copy()
    c, m = map(np.array, zip(*w))
    e = SIGNS[c]
    weights = e[:, c]*m
    lp = log(max(2, np.dot(x, m*((c == H).astype(int) - (c == L)))))
    with np.errstate(all="raise"):
        for _ in range(60):
            dif = x[:, None] - x
            np.fill_diagonal(dif, 1)
            h = t + x*x
            val = (np.log(abs(dif))*weights).sum(1) + e[:, K]*lp + e[:, H]*np.log(h)
            if max(abs(val)) < 1e-10:
                return x, lp, t
            j = -weights/dif
            np.fill_diagonal(j, -j.sum(1) + e[:, H]*2*x/h)
            j = np.column_stack([j[:, 1:-1], e[:, K]])
            if fixed:
                j = np.delete(j, skip, 0)
                val = np.delete(val, skip)
            else:
                j = np.column_stack([j, e[:, H]/h])
            step = np.linalg.solve(j, -val)
            dt = 0 if fixed else step[-1]
            dx = np.r_[0., step[:len(x)-2], 0.]
            scale = max(1, max(-np.diff(dx)/np.diff(x))/0.6, -dt/(0.4*t))
            x += dx/scale
            lp += step[len(x)-2]/scale
            t += dt/scale
            require(2 < t < 90 and abs(lp) < 8, "far iterate")
    raise ValueError("no floating seed")


def ratios(w, x, lp, t, skip):
    """Return the exact log ratios and their Jacobian as Arb enclosures."""
    fixed = skip is not None
    equations, jacobian = [], []
    for i, (c, _) in enumerate(w):
        if i == skip:
            continue
        h = t + x[i]*x[i]
        # Entries pK, (t+X²)H, -L in the polynomial identity.
        sign = [1, 1, -1]
        val = lp*SIGN[c][K] + h.log()*SIGN[c][H]
        row = [arb(0)]*len(w)
        for j, (letter, mult) in enumerate(w):
            if letter == c:
                continue
            gap = x[i] - x[j]
            if j < i and mult % 2:
                sign[letter] *= -1
            power = SIGN[c][letter]*mult
            val += abs(gap).log()*power
            row[j] = -power/gap
        require(sign[(c+1) % 3] == -sign[(c+2) % 3], "ratio sign")
        row[i] = -sum(row) + SIGN[c][H]*2*x[i]/h
        d = row[1:-1] + [arb(SIGN[c][K])]
        if not fixed:
            d.append(SIGN[c][H]/h)
        equations.append([val])
        jacobian.append(d)
    return arb_mat(equations), arb_mat(jacobian)


def enclose(w, sample, base, skip, bits):
    fixed = base is not None
    d = sum(m for c, m in w if c == L)
    require([sum(j for letter, j in w if letter == c) for c in (K, H)] == [d-1, d-2],
            "fiber degrees")
    require(len(w) == d + int(fixed) and fixed == (skip is not None), "system size")
    x, lp, t = sample
    x = [arb(float(v)) for v in x]
    lp = arb(float(lp))
    t = base if fixed else arb(float(t))
    r = arb(2)**(-bits)
    for _ in range(6):
        require(x[0] == 1 and x[-1] == -1 and t > 9 + r and t < 60, "anchors or height")
        gaps = [a-b for a, b in zip(x, x[1:])]
        require(all(g > 4*r for g in gaps), "mark order")
        f, jac = ratios(w, x, lp, t, skip)
        # This solve is only for recentering. At acceptance bound the whole inverse.
        if all(abs(v) < r for v in f):
            inv = jac.inv()
            norm = max(sum(abs(v).upper() for v in row).upper() for row in inv.tolist())
            g = min(gaps)
            require(64*d*norm*r < g*g/2, "derivative variation")
            step = inv*f
            if all(abs(v) < r/4 for v in step):
                err = arb(0, r)
                return Box(tuple([x[0]] + [v+err for v in x[1:-1]] + [x[-1]]),
                           (lp+err).exp(), t if fixed else t+err)
        else:
            step = jac.solve(f)
        for i in range(1, len(x)-1):
            x[i] = (x[i] - step[i-1, 0]).mid()
        lp = (lp - step[len(x)-2, 0]).mid()
        if not fixed:
            t = (t - step[len(x)-1, 0]).mid()
    raise ValueError("ball iteration")


def solve(w, seed, start, base=None, skip=None):
    """Fix the two endpoints. Free T for a tree, fix it for a split run."""
    s = approximate(w, seed, start, skip, base is not None)
    return enclose(w, s, base, skip, 72 if base is not None else 120)


def insert_seed(x, i, factor):
    """Insert a new position between x[i] and x[i+1]."""
    if 0 < i < len(x)-2:
        return np.insert(x, i+1, (x[i]+x[i+1])/2)
    if i == len(x)-2:
        return -insert_seed(-x[::-1], 0, factor)[::-1]
    u = (1+x[1:-1])/(1-x[1:-1])
    a = u[0]
    if not factor and a >= 8:
        z = np.append(u, u[-1])
        v = np.maximum(np.insert(u, 0, a), z + np.maximum(0, 10*z-a)/(9*np.sqrt(a)))
    else:
        v = np.insert(u, 0, (factor or 1.5)*a)
    return np.r_[1., (v-1)/(v+1), -1.]


def grow(vertices, parent, i):
    w = word(vertices)
    if len(w) == 3:
        return solve(w, np.array([1., .25, -1.]), 9.5)
    x, t = parent.sample()
    for factor in [0, 1.25, 1.08, 1.02, 2., 1.5]:
        try:
            return solve(w, insert_seed(x, i, factor), t)
        except (ValueError, FloatingPointError, ZeroDivisionError, np.linalg.LinAlgError):
            continue
    raise ValueError(f"no certified insertion at {vertices[i+1]}, size {len(w)}")


def tree(vertices, reference, refbox):
    x, t = refbox.sample()
    seed = np.interp([float(v) for v in vertices], [float(v) for v in reference], x)
    return solve(word(vertices), seed, t)


def axis(w, box, index, count, base):
    """The slot after count entries of group index, in polygon order."""
    i = index
    c, m = w[i]
    require(0 < count < m, "slot")
    split = w[:i]+((c, count), (c, m-count))+w[i+1:]
    x, _ = box.sample()
    for skip in [i, i+1, 0]:
        for orient in [1, -1]:
            if not 0 <= i-orient < len(w):
                continue
            for frac in [.5, .2, .1, .75, .05, .01, .9, .002]:
                seed = np.insert(x, i, x[i])
                seed[i+int(orient < 0)] += frac*(x[i-orient]-x[i])
                try:
                    return split, solve(split, seed, float(base.mid()), base, skip)
                except (ValueError, FloatingPointError, ZeroDivisionError, np.linalg.LinAlgError):
                    continue
    raise ValueError(f"no certified axis {i}, {count}")
