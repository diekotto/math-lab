"""Local obstruction for the six horizontally odd directions (1534 edges)."""
from itertools import combinations, product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

# Each column has two marks of absolute value 1. Each row lists half the
# sum of the marks followed by half their signed sum in each direction.
PROFILE = {
    0:  (0, -1, -1, 1, -1,  1, -1),
    3:  (0, -1, -1, 1, -1,  1, -1),
    5:  (0, -1, -1, 1, -1,  0,  0),
    9:  (1,  1,  1, 1,  1,  0,  0),
    18: (0, -1, -1, 0,  0,  1, -1),
    34: (1,  1,  1, 0,  0,  1,  1),
}
BITS = [1 << i for i in range(9)]


def instance():
    variables = {}
    clauses = []

    def var(key):
        return variables.setdefault(key, len(variables)+1)

    def edge(v, bit):
        return var((v & ~bit, bit))

    def exactly(literals, k):
        clauses.extend([-j for j in c] for c in combinations(literals, k+1))
        clauses.extend(list(c) for c in combinations(literals, len(literals)-k+1))

    for v in range(512):
        for i, j in combinations(BITS, 2):
            if v & (i | j):
                continue
            if not any((t & 63) in PROFILE for t in (v, v^i, v^j, v^i^j)):
                continue
            sides = [edge(v, i), edge(v, j), edge(v^j, i), edge(v^i, j)]
            for signs in product((-1, 1), repeat=4):
                if (j < 64 and sum(signs) % 4 == 0) or signs[:2] == signs[2:]:
                    clauses.append([s*b for s, b in zip(signs, sides)])

    neighbours = {x ^ i for x in PROFILE for i in BITS[:6]}
    for x in neighbours:
        for z in range(8):
            exactly([edge(64*z+x, b) for b in BITS], 6)

    for x, (w, *flow) in PROFILE.items():
        marks = {s: [var((s, x, z)) for z in range(8)] for s in (-1, 1)}
        for s in (-1, 1):
            exactly(marks[s], 1+s*w)
        for z in range(8):
            p, q = marks[1][z], marks[-1][z]
            clauses.append([-p, -q])
            exactly([edge(64*z+x, b) for b in BITS] + [p, -q], 7)
        for i, f in zip(BITS[:6], flow):
            if f:
                for s in (-1, 1):
                    for z in range(8):
                        clauses.append([-marks[s][z], s*f*edge(64*z+x, i)])
            else:
                for y, z in combinations(range(8), 2):
                    for a, b, t in product((-1, 1), repeat=3):
                        clauses.append([-marks[a][y], -marks[b][z],
                                        t*a*edge(64*y+x, i), t*b*edge(64*z+x, i)])
    # Translate the positive mark of column zero to vertical position zero.
    clauses.append([var((1, 0, 0))])
    return len(variables), clauses


def verify(clauses, proof):
    # Replay every addition using only previously established clauses.
    known = dict(enumerate(clauses, 1))
    steps = 0
    for line in proof:
        words = line.split()
        if words[1] == "d":
            continue
        key, *data = map(int, words)
        stop = data.index(0)
        lemma, hints = data[:stop], data[stop+1:]
        if not hints or hints[-1] != 0 or key <= 0 or key in known:
            raise ValueError(f"Bad LRAT record {key}")
        false = set(lemma)
        for index in hints[:-1]:
            if index <= 0:
                raise ValueError(f"Expected a RUP step in record {key}")
            left = set(known[index]) - false
            if not left:
                break
            if len(left) != 1:
                raise ValueError(f"Clause {index} is not unit in record {key}")
            false.add(-left.pop())
        else:
            raise ValueError(f"No contradiction in record {key}")
        steps += 1
        if not lemma:
            return steps
        known[key] = lemma
    raise ValueError("No empty clause in proof")


def check():
    n, clauses = instance()
    with TemporaryDirectory() as folder:
        src = Path(folder) / "six.cnf"
        dst = Path(folder) / "six.lrat"
        with src.open("w") as out:
            print("p cnf", n, len(clauses), file=out)
            for c in clauses:
                print(*c, 0, file=out)
        result = run(["cadical", "--plain", "--lrat", "--no-binary", "-q", src, dst],
                     timeout=15, capture_output=True, text=True)
        if result.returncode != 20:
            raise RuntimeError(f"CaDiCaL returned {result.returncode} {result.stderr}")
        with dst.open() as proof:
            print(n, "variables,", len(clauses), "clauses,", verify(clauses, proof),
                  "verified additions through the empty clause")


if __name__ == "__main__":
    check()
