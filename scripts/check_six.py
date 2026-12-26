"""Exact arithmetic for the known order-six boundary witness."""
from fractions import Fraction as Q


def cubic(a):
    return 1 + 2 * a - 2 * a**2 - 2 * a**3


def sextic(d):
    return 16 * d**6 - 16 * d**4 + 1


def product(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    lo, hi = Q("0.854637"), Q("0.854638")
    l, r = Q("0.962973955961026"), Q("0.962973955961028")
    require(cubic(lo) > 0 > cubic(hi), "cubic bracket")
    require(3 * lo**2 > 1 and 2 - 4 * lo - 6 * lo**2 < 0, "signs and monotonicity")
    require(lo < 2 * l**2 - 1 < 2 * r**2 - 1 < hi, "compatible brackets")
    require(3 * l**2 > 2 and sextic(l) < 0 < sextic(r), "largest positive root")

    # Equalities between polynomials of degree at most six follow from
    # seven distinct evaluations. Coefficients below ascend in u = s^2.
    for d in range(7):
        a = 2 * d**2 - 1
        k = 3 * a**2 - 1
        require(cubic(a) == -sextic(d), "change of variable")
        ax = product([1, -2 * a, 1], product([a, 1], [a, 1]))
        by = product([-1, 1], [a**2, k])
        for j, coeff in enumerate(by):
            ax[j] += coeff
        require(ax == [0, cubic(a), 0, 0, 1], "boundary identity")
    print("PASS order six: root isolation and boundary identity")


if __name__ == "__main__":
    main()
