"""Contrasta las dos desigualdades de los extremos en reglas pequeñas."""

from itertools import combinations, combinations_with_replacement, pairwise


def sidon(limit):
    for size in range(1, limit + 1):
        for marks in combinations(range(1, limit + 1), size):
            sums = [x + y for x, y in combinations_with_replacement(marks, 2)]
            if len(set(sums)) == len(sums):
                yield marks


def moments(u):
    a = sum(x**2 for x in u)
    b = sum((x - y)**2 for x, y in pairwise([0, *u, 0]))
    return len(u), a, b, sum(u)


def check():
    weights = [moments([1] * w) for w in range(1, 15)]
    weights.extend(map(moments, ([1, 2, 3, 2, 1], [1, 0, 0, 3], [0, 1, 2, 1])))
    if weights[-1] != (4, 6, 4, 4):
        raise ArithmeticError(weights[-1])
    rules = finite = smooth = 0
    for M in range(1, 15):
        for marks in sidon(M):
            rules += 1
            m = len(marks)
            for h in range(1, M // 2 + 1):
                groups = [[x for x in marks if x <= h], [x for x in marks if x > M - h]]
                sizes = list(map(len, groups))
                variance = sum((x - y)**2 for group in groups for x, y in combinations(group, 2))
                for w, a, b, c in weights:
                    J, H = M + w - 1, h + w - 1
                    if 2 * H <= J and w == a == c:
                        finite += 1
                        excess = max(J * min(sizes) - m * H, 0)
                        if 2 * w * excess**2 > H * J * ((m - 1 + w) * J - w * m**2):
                            raise ArithmeticError(M, marks, h, w)
                    smooth += 1
                    lhs = a * sum(t * t for t in sizes) - b * variance
                    if J * (lhs - (m - 1) * a) > c * c * (J - (m - sum(sizes))**2):
                        raise ArithmeticError(M, marks, h, w, a, b, c)
    print(f"{rules} reglas, {finite} cotas rectangulares, {smooth} cotas con pesos")


if __name__ == "__main__":
    check()
