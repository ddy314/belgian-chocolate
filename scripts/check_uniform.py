"""Complete the odd-cap comparison for m >= 43 by charges and angular bounds."""

from concurrent.futures import ThreadPoolExecutor
from functools import cache
from os import cpu_count, environ

from flint import arb, ctx

from angle_bounds import Angles, Budgets, CUT, joint
from height_boxes import HEIGHT, Trees, compile_solver, read_sequence, require
from split_prices import ball, count_tail

WORKERS = int(environ.get("CHOCOLATE_WORKERS", min(12, cpu_count() or 1)))
BATCHES = (50, 65, 92, 130, 180, 250, 400, 600, 779, 2399)


def balanced(log_height):
    return (arb(3).sqrt()*(arb(log_height)/HEIGHT).exp()).atan()/arb.pi()


def global_bounds(t, heights):
    require(balanced(heights[42][0]) > arb(446)/1000, "preceding even lower bound")
    lengths = [b-a for a, b in zip(t.values, t.values[1:])]
    upper = balanced(heights[-1][1])+4*ball(sum(x*x for x in lengths))
    require(upper < (arb(34)/5).atan()/arb.pi(), "height ceiling")
    print("PASS previous level above 0.446 and all tree heights below 6.8", flush=True)


def angles(budget, cases, pool):
    """Cover all ear directions, refining only inconclusive group bounds."""
    table = {}

    @cache
    def lookup(mask):
        if mask in table:
            return table[mask]
        return budget.t.positions(mask)

    group = joint(cases)
    require(500*group.tau < HEIGHT, "scale of angle comparison")
    a = Angles(budget, group, lookup)
    masks = sorted(a.masks(), key=lambda mask: (-mask.bit_count(), mask))
    table.update(zip(masks, pool.map(budget.t.positions, masks)))
    a.corners()
    refine = []
    for e, s in a.edges:
        value = a.bound(group, e, s, False)
        if value < CUT:
            a.record(value, 0)
        else:
            refine.append((e, s))

    def level(r):
        sub = Angles(budget, group, lookup)
        sub.corner = a.corner
        for e, s in refine:
            sub.refine(r, e, s)
        return sub.report

    reports = [a.report]
    if refine:
        reports.extend(pool.map(level, cases))
    n, largest, depth = zip(*reports)
    print("group", cases[0].m, cases[-1].m, len(cases), len(a.edges), len(refine),
          lookup.cache_info().currsize, sum(n), max(largest), max(depth), flush=True)
    return lookup.cache_info().currsize, sum(n), max(largest), max(depth)


def check_angles(t, heights, pool):
    b = Budgets(t, heights)
    cases = b.cases()
    print(f"PASS budgets, {len(cases)} sizes left from {cases[0].m} "
          f"through {cases[-1].m}", flush=True)
    done, reports = 0, []
    for end in BATCHES:
        group = [r for r in cases if r.m <= end]
        if group:
            reports.append(angles(b, group, pool))
        done += len(group)
        cases = [r for r in cases if r.m > end]
    require(not cases, "all sizes covered")
    boxes, bounds, largest, depth = zip(*reports)
    print("PASS angular bounds", done, sum(boxes), sum(bounds), max(largest), max(depth),
          flush=True)


def main():
    ctx.prec = 128
    t = Trees(read_sequence(), compile_solver())
    require(set(t.values[1:-1]) == count_tail(), "complete candidate universe")
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        def report(i, _):
            print(f"checked {i} chain prefixes", flush=True)
        heights = t.chain(pool, report)
        global_bounds(t, heights)
        check_angles(t, heights, pool)
    print("PASS all odd caps from 87", flush=True)


if __name__ == "__main__":
    main()
