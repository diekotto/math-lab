"""Check facet extensions and all alternative bridge sets by alternating paths."""

from collections import Counter
from itertools import combinations

from pairs import BITS, witnesses


def extensions(face, layer, axes, bit):
    degrees = Counter(x for edge in face for x in edge)
    special = [x for x in layer if degrees[x] not in (5, 6)]
    if len(face) != 682 or len(special) != 2 or any(degrees[x] not in (4, 7) for x in special):
        raise ValueError(special)
    x, y = special
    adjacent = x ^ y in axes
    base = {v for v in layer if degrees[v] <= 5}
    bridges = [base]
    for c in special:
        if degrees[c] == 7:
            if not adjacent:
                raise ValueError("Isolated vertex of degree seven")
            bridges.append(base ^ {c} ^ {c ^ i for i in axes if degrees[c ^ i] in (5, 6)})
    for subset in bridges:
        graph = face | {tuple(sorted((v, v ^ bit))) for v in subset}
        for v in layer:
            for i in axes:
                if not v & i and (((v, v+i) in face) ^ ((v in subset) == (v+i in subset))):
                    graph.add((v ^ bit, (v+i) ^ bit))
        if len(graph) != (1532 if adjacent else 1530):
            raise ValueError((x, y, len(graph)))
        for i, j in combinations((*axes, bit), 2):
            for v in range(512):
                if not v & (i | j):
                    q = ((v, v+i), (v, v+j), (v+i, v+i+j), (v+j, v+i+j))
                    if sum(e in graph for e in q) not in (1, 3):
                        raise ValueError(q)
        yield graph


def exchange(graph, bits, bit):
    mask = sum(bits) ^ bit
    layer = {v for v in range(512) if v & mask == v}
    present = {x for x in layer if (x, x+bit) in graph}
    links = {x: set() for x in layer - present}
    for x, y in graph:
        if x & bit or y & bit or (x+bit, y+bit) not in graph:
            continue
        if (x in present) == (y in present):
            raise ValueError("Expected odd squares")
        if x in present:
            x, y = y, x
        links[x].add(y)
    match = {}

    def augment(x, visited):
        for y in links[x]:
            if y in visited:
                continue
            visited.add(y)
            if y not in match or augment(match[y], visited):
                match[y] = x
                return True
        return False

    for x in links:
        if not augment(x, set()):
            raise ValueError(("Improvement", x))
    # A tight set must avoid all right vertices outside its own matching.
    left = set(links)
    while True:
        bad = {x for x in left if any(match.get(y) not in left for y in links[x])}
        if not bad:
            return {x: links[x] for x in left}
        left -= bad


def verify(graph):
    facets = alternatives = ties = 0
    for bit in BITS:
        if exchange(graph, BITS, bit):
            raise ValueError(("Non-unique bridges", bit))
        axes = tuple(i for i in BITS if i != bit)
        for side in (0, bit):
            layer = {x for x in range(512) if x & bit == side}
            face = {(x, y) for x, y in graph if x in layer and y in layer}
            if len(face) != 682:
                continue
            results = list(extensions(face, layer, axes, bit))
            if results.count(graph) != 1:
                raise ValueError(("Inverse extension", bit, side))
            facets += 1
            alternatives += len(results) - 1
            flat = {(x & ~bit, y & ~bit) for x, y in face}
            for i in axes:
                tight = exchange(flat, axes, i)
                if len(tight) > 1 or any(len(n) != 1 for n in tight.values()):
                    raise ValueError(tight)
                ties += bool(tight)
    return facets, alternatives, ties


if __name__ == "__main__":
    for cycles, graph in witnesses():
        print(cycles, "unique in all cuts, facets / further extensions / swaps", verify(graph))
