"""Exact signed-degree check for the exceptional central exchange in Q9."""

from itertools import combinations, product


def tournaments():
    # Fix the three wins of 0. Each triple is transitive or cyclic up to relabelling.
    for a, b in product((False, True), repeat=2):
        for mask in range(512):
            wins = [{1, 2, 3}, {2}, {3}, set(), {0, 5}, {0, 6}, {0}]
            wins[3 if a else 1].add(1 if a else 3)
            wins[6 if b else 4].add(4 if b else 6)
            for i, j in product(range(1, 4), range(4, 7)):
                if mask >> (3*(i-1)+j-4) & 1:
                    wins[i].add(j)
                else:
                    wins[j].add(i)
            if all(len(row) == 3 for row in wins):
                yield wins


def equations(wins):
    degree = [6]*512
    known = {}
    for t in (0, 128):
        degree[t], degree[t+256] = 8, 7
        known[t], known[t+256] = 1, (1 if t else -1)
        for i in range(7):
            x = t + (1 << i)
            degree[x] = 5
            known[x], known[x+256] = 1, known[t+256]
        for i, j in combinations(range(7), 2):
            known[t+(1 << i)+(1 << j)] = 1 if (j in wins[i]) == bool(t) else -1
    for x in range(512):
        row = {x: 9-2*degree[x]}
        for i in range(9):
            b = 1 << i
            row[x ^ b] = (-1)**((x & (b-1)).bit_count())
        target = -sum(c*known[v] for v, c in row.items() if v in known)
        free = {v: c for v, c in row.items() if v not in known}
        if free or target:
            yield free, target


def feasible(rows):
    # For each equation keep the sum still required and the remaining absolute mass.
    need = [b for _, b in rows]
    mass = [sum(map(abs, row.values())) for row, _ in rows]
    uses = [[] for _ in range(512)]
    for i, (row, _) in enumerate(rows):
        for x, c in row.items():
            uses[x].append((i, c))
    assigned = [0]*512
    stack = []
    calls = 0

    def assign(x, value):
        assigned[x] = value
        stack.append(x)
        for i, c in uses[x]:
            need[i] -= c*value
            mass[i] -= abs(c)

    def visit(start):
        nonlocal calls
        calls += 1
        while start < len(stack):
            for i, _ in uses[stack[start]]:
                if abs(need[i]) > mass[i]:
                    return False
                for x, c in rows[i][0].items():
                    if not assigned[x] and 2*abs(c) > mass[i]-abs(need[i]):
                        assign(x, 1 if c*need[i] > 0 else -1)
            start += 1
        best = top = -1
        for x, terms in enumerate(uses):
            if terms and not assigned[x]:
                score = sum(160//(mass[i]-abs(need[i])-abs(c)+1) for i, c in terms)
                if score > best:
                    best, top = score, x
        if top < 0:
            return True
        for sign in (-1, 1):
            assign(top, sign)
            if visit(start):
                return True
            while len(stack) > start:
                x = stack.pop()
                for i, c in uses[x]:
                    need[i] += c*assigned[x]
                    mass[i] += abs(c)
                assigned[x] = 0
        return False

    for i, (row, _) in enumerate(rows):
        if abs(need[i]) > mass[i]:
            return False, 0
        for x, c in row.items():
            if not assigned[x] and 2*abs(c) > mass[i]-abs(need[i]):
                assign(x, 1 if c*need[i] > 0 else -1)
    return visit(0), calls

if __name__ == "__main__":
    counts = []
    for wins in tournaments():
        ok, calls = feasible(list(equations(wins)))
        if ok:
            raise ValueError(("Possible central exchange", wins))
        counts.append(calls)
    if len(counts) != 13:
        raise ValueError(counts)
    print("Central tournaments excluded, tree sizes", counts)
