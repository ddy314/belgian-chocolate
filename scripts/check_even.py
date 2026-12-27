"""Certify the unique even winners using conditional split charges."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path

from flint import ctx

from check_uniform import WORKERS, check_angles, global_bounds
from height_boxes import BUILD, HEIGHT, Trees, bits, compile_solver, read_sequence, require
import numpy as np
from split_prices import count_tail

# Counts here are numbers of splits. Cap 2m has m - 1 splits.
FIRST, LAST, CORE = 43, 1023, 1110
WINDOW = HEIGHT // (2 * 10**10)
GAP = HEIGHT // (25 * 10**9)


def prefix(k):
    return (1 << k) - 1


class Values:
    """Use chronological indices in bit sets and Farey order for the solver."""

    def __init__(self, trees, heights):
        self.t = trees
        self.seq = trees.seq[:CORE]
        self.fractions = [trees.values[v] for v in self.seq]
        require(len(trees.seq) == 2389 and len(heights) == 2390, "chain size")
        self.known = {prefix(k): pair for k, pair in enumerate(heights[:CORE+1])}
        rank = {v: j for j, v in enumerate(self.seq)}
        vertices = sum(1 << v for v in self.seq)

        def chronological(mask):
            return sum(1 << rank[v] for v in bits(mask & vertices))

        self.up = [chronological(trees.up[v]) for v in self.seq]
        self.down = [chronological(trees.down[v]) for v in self.seq]
        self.charges = [b[1]-a[0] for a, b in zip(heights, heights[1:])]
        require(min(self.charges) > 0, "positive increments")
        # Every unlisted split has gain at most 1/(260 * 2402).
        den = 260 * 2402
        self.outside = max((HEIGHT+den-1)//den, *self.charges[CORE:])

    def legal(self, mask):
        return all(self.up[j] & ~mask == 0 for j in bits(mask))

    def compute(self, mask):
        require(self.legal(mask), "all parents present")
        t = self.t
        marks = sorted([0, t.n-1] + [self.seq[j] for j in bits(mask)])
        ref = t.samples[len(marks)-2]
        data = t.arguments(marks)
        x = np.interp(data[0], ref.vertices, ref.points)
        sample = t.guess(data, x, ref.params[0])
        return tuple(map(int, t.certify(sample)[-1]))

    def extend(self, pool, masks):
        new = sorted(set(masks).difference(self.known), key=int.bit_count, reverse=True)
        self.known.update(zip(new, pool.map(self.compute, new)))
        return len(new)

    def labels(self, mask):
        return " ".join(str(self.fractions[j]) for j in bits(mask)) or "-"


def conditional(values, pool):
    """Bound a later increment after deleting specified earlier splits."""
    w, v = values.charges, values.fractions
    watched = []
    # This choice affects sharpness only. All omitted interactions remain
    # covered by supermodularity. Indices start at zero.
    for j in range(CORE):
        watched.append(sum(1 << i for i in range(j)
                           if w[i] < w[j] and not (values.up[j] & (1 << i))
                           and (i+j)*abs(v[i]-v[j]) <= 24))
    queries = {}
    for j, earlier in enumerate(watched):
        missing = earlier
        while missing:
            base = prefix(j)
            for i in bits(missing):
                base &= ~values.down[i]
            queries[j, missing] = base, base | (1 << j)
            missing = (missing-1) & earlier
    count = values.extend(pool, (x for pair in queries.values() for x in pair))
    charge = {(j, 0): w[j] for j in range(CORE)}
    for key, (base, child) in queries.items():
        charge[key] = values.known[child][1] - values.known[base][0]
    print("conditional increments", sum(s.bit_count() for s in watched),
          len(queries), count, flush=True)
    return watched, charge


def components(watched):
    neighbors = watched.copy()
    for j, earlier in enumerate(watched):
        for i in bits(earlier):
            neighbors[i] |= 1 << j
    todo = prefix(len(watched))
    while todo:
        part, queue = 0, todo & -todo
        while queue:
            bit = queue & -queue
            part |= bit
            queue = (queue | neighbors[bit.bit_length()-1]) & ~part
        todo &= ~part
        yield part


def profiles(values, watched, charge):
    """All choices in one component, sorted by count then by upper bound."""
    for part in components(watched):
        cols = [[] for _ in range(part.bit_count()+1)]
        mask = part
        while True:
            if all(values.up[j] & part & ~mask == 0 for j in bits(mask)):
                cost = sum(charge[j, watched[j] & ~mask] for j in bits(mask))
                cols[mask.bit_count()].append((cost, mask))
            if not mask:
                break
            mask = (mask-1) & part
        require(all(cols), "each component count realizable")
        yield [sorted(col, reverse=True) for col in cols]


class Bounds:
    def __init__(self, values, watched, charge):
        self.values = values
        self.groups = list(profiles(values, watched, charge))
        self.rows = [[0]]
        for group in self.groups:
            prev = self.rows[-1]
            row = []
            for k in range(min(LAST+1, len(prev)+len(group)-1)):
                first = max(0, k+1-len(prev))
                last = min(k, len(group)-1)
                row.append(max(prev[k-a]+group[a][0][0] for a in range(first, last+1)))
            self.rows.append(row)
        self.upper = self.rows[-1]
        sizes = [len(g)-1 for g in self.groups]
        print("components", len(sizes), sum(n > 1 for n in sizes), max(sizes),
              "outside charge", values.outside, flush=True)

    def candidates(self, k, cutoff):
        """Enumerate every legal core set whose upper charge reaches cutoff."""
        stack = [(len(self.groups), k, cutoff, 0)]
        while stack:
            i, n, need, mask = stack.pop()
            if i == 0:
                require(n == 0 and need <= 0 and mask.bit_count() == k, "complete set")
                if self.values.legal(mask):
                    yield mask
                continue
            prev = self.rows[i-1]
            for a, col in enumerate(self.groups[i-1]):
                r = n-a
                if r < 0:
                    break
                if r >= len(prev):
                    continue
                for score, entry in col:
                    if prev[r]+score < need:
                        break
                    stack.append((i-1, r, need-score, mask | entry))

    def outside_bound(self, k):
        return max(self.upper[i]+(k-i)*self.values.outside for i in range(k))


def check_even(trees, heights, pool):
    values = Values(trees, heights)
    bounds = Bounds(values, *conditional(values, pool))
    sizes = range(FIRST, LAST+1)
    # Each trial only gives a lower bound. A prefix is always available.
    trials = {k: next(bounds.candidates(k, bounds.upper[k]), prefix(k)) for k in sizes}
    n_trial = values.extend(pool, trials.values())
    lower = {k: max(values.known[trials[k]][0], heights[k][0]) for k in sizes}
    lists = {}
    for k in sizes:
        require(bounds.outside_bound(k) < lower[k]-WINDOW, f"outside comparison at {k}")
        lists[k] = list(bounds.candidates(k, lower[k]-WINDOW))
    n_more = values.extend(pool, (s for row in lists.values() for s in row))
    print("tree comparisons", n_trial, n_more, sum(map(len, lists.values())),
          max(map(len, lists.values())), flush=True)

    old = prefix(FIRST-1)
    initial = Path(__file__).with_name("split_chain.txt").read_text().split()
    initial = list(map(Fraction, initial))
    require(set(initial[:FIRST-1]) == set(values.fractions[:FIRST-1]),
            "starting winner matches the previous certificate")
    changes, margins = [], []
    report = ["cap\tg_lower\tg_upper\tother_upper\tdeleted\tinserted"]
    for k in sizes:
        ranked = sorted(((values.known[s], s) for s in lists[k]), reverse=True)
        (low, high), winner = ranked[0]
        require(low >= lower[k], "cutoff witnessed")
        other = max([lower[k]-WINDOW] + [u for (_, u), _ in ranked[1:]])
        require(low > other+GAP, f"unique winner at {k} splits")
        cap = 2*(k+1)
        if cap <= 164:
            expected = (initial[:k] if cap < 164 else
                        initial[:79]+[Fraction(5, 13), Fraction(5, 14)])
            require({values.fractions[j] for j in bits(winner)} == set(expected),
                    f"comparison with the greedy path at cap {cap}")
        margins.append((low-other, cap))
        if old & ~winner:
            changes.append((cap, (old & ~winner).bit_count()))
        report.append(f"{cap}\t{low}\t{high}\t{other}\t"
                      f"{values.labels(old & ~winner)}\t{values.labels(winner & ~old)}")
        old = winner

    # Identify the closest pair over all the new levels.
    margin, cap = min(margins)
    k = cap//2-1
    pairs = sorted(((values.known[s], s) for s in lists[k]), reverse=True)
    (first, winner), (second, runner) = pairs[:2]
    require(second[0] > max([lower[k]-WINDOW] + [u for (_, u), _ in pairs[2:]]),
            "unique second place")
    upper_gap = first[1]-second[0]
    require(upper_gap < min(m for m, n in margins if n != cap), "closest level")
    require(upper_gap < WINDOW, "second place in the comparison")
    print("closest gap", cap, margin, upper_gap, values.labels(winner & ~runner),
          values.labels(runner & ~winner), flush=True)
    print("nonnested steps", len(changes), changes[0], max(changes, key=lambda z: z[1]),
          flush=True)
    (BUILD / "even-winners.tsv").write_text("\n".join(report)+"\n", encoding="utf-8")
    print("PASS unique even winners", 2*(FIRST+1), 2*(LAST+1), len(report)-1, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-uniform", action="store_true",
                        help="reuse the chain to check the high odd orders as well")
    args = parser.parse_args()
    ctx.prec = 128
    trees = Trees(read_sequence(), compile_solver())
    require(set(trees.values[1:-1]) == count_tail(), "complete charge list")
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        heights = trees.chain(pool, lambda k, _: print("chain", k, flush=True))
        global_bounds(trees, heights)
        check_even(trees, heights, pool)
        if args.with_uniform:
            print("Running uniform", flush=True)
            check_angles(trees, heights, pool)
            print("PASS all odd caps from 87", flush=True)


if __name__ == "__main__":
    main()
