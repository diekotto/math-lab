"""Integer certificates for subgraphs retaining two directions of a witness."""

from itertools import combinations

from check import DATA, check, example


BITS = tuple(1 << i for i in range(9))


def read(path):
    return {tuple(map(int, row.split())) for row in path.read_text().splitlines()}


def switch(graph):
    # The central square varies in bits 0 and 4. Take its radius-one neighbourhood.
    inside = {x for x in range(512) if ((x ^ 412) & ~17).bit_count() <= 1}
    cut = {(x, x+i) for x in range(512) for i in BITS
           if not x & i and (x in inside) != (x+i in inside)}
    if len(cut) != 168 or len(cut & graph) != 84:
        raise ValueError("Unexpected cut size")
    return graph ^ cut


def witnesses():
    first = read(DATA / "edges_q9_1532.txt")
    second = read(DATA.parent / "testigo_dieciseis.txt")
    return [
        (7736, first), (7733, second), (7737, switch(first)), (7742, switch(second)),
        (7708, read(DATA / "q9b_spin_6.txt")), (7726, set(example())),
    ]


def blockers(graph):
    index = {e: k for k, e in enumerate(sorted(graph))}
    options = {(x, x+i): [] for x in range(512) for i in BITS
               if not x & i and (x, x+i) not in graph}
    for i, j in combinations(BITS, 2):
        for x in range(512):
            if x & (i | j):
                continue
            q = [(x, x+i), (x, x+j), (x+i, x+i+j), (x+j, x+i+j)]
            absent = [e for e in q if e not in graph]
            if len(absent) == 1:
                options[absent[0]].append(tuple(index[e] for e in q if e in graph))
    if len(options) != 772 or not all(options.values()):
        raise ValueError("Missing or unblocked edge")
    return index, options


def certify(index, options, fixed, retain=None, forbid=None):
    if (retain is not None and retain not in index) or (forbid is not None and forbid not in options):
        raise ValueError("Invalid extra condition")
    # Zero for fixed edges. Otherwise the price is 2 to the power of the load.
    prices = [int(not ((x ^ y) & fixed) and (x, y) != retain) for x, y in index]
    groups = [terms for e, terms in sorted(options.items()) if e != forbid]
    for k in range(1, 401):
        for terms in groups:
            a, b, c = min(terms, key=lambda t: prices[t[0]] + prices[t[1]] + prices[t[2]])
            prices[a] *= 2
            prices[b] *= 2
            prices[c] *= 2
        if max(prices) < 1 << k:
            return k
    raise ValueError(f"No certificate for {fixed=}, {retain=}, {forbid=}")


if __name__ == "__main__":
    graphs = witnesses()
    for i, (cycles, graph) in enumerate(graphs):
        profile = [168] + ([170]*7 + [174] if i < 4 else [170]*6 + [172]*2)
        check(sorted(graph), profile, cycles)
        index, options = blockers(graph)
        pairs = [a | b for a, b in combinations(BITS, 2) if i >= 4 or a | b != 17]
        rounds = [certify(index, options, pair) for pair in pairs]
        print(cycles, len(rounds), "strict certificates, maximum rounds", max(rounds))

    edge = (12, 268)
    for i in (0, 1):
        a, b = graphs[i][1], graphs[i+2][1]
        if any((u ^ v) & 17 for u, v in a ^ b):
            raise ValueError("The fixed directions differ")
        positive = certify(*blockers(a), 17, retain=edge)
        negative = certify(*blockers(b), 17, forbid=edge)
        print(graphs[i][0], graphs[i+2][0], "exceptional pair, rounds", positive, negative)
