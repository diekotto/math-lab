"""Comprobación de la regla de 121 marcas y las ventanas que la acortan."""

from collections import Counter
from itertools import combinations

V = 16513
L = 14917
D = (
    0, 1, 33, 230, 249, 516, 750, 799, 914, 1057, 1174, 1256, 1386, 1427, 1492,
    1545, 2293, 2837, 2867, 2988, 3027, 3219, 3749, 3817, 3931, 3957, 4076, 4136,
    4371, 4378, 4456, 4543, 4840, 4909, 5035, 5327, 5335, 5389, 5591, 5713, 5900,
    6036, 6264, 6281, 6316, 6554, 6674, 6755, 6897, 7051, 7144, 7158, 7167, 7269,
    7314, 7319, 7325, 7361, 7488, 7769, 7949, 7969, 7993, 8082, 8137, 8220, 8435,
    8472, 8645, 9056, 9072, 9180, 9455, 9584, 9769, 9828, 10202, 10474, 10489,
    10569, 10665, 10930, 10964, 11021, 11034, 11241, 11327, 11510, 11573, 11719,
    11723, 11750, 11851, 11912, 12196, 12433, 12504, 12581, 12639, 12690, 12715,
    12718, 12736, 12940, 13030, 13040, 13052, 13124, 13273, 13378, 13783, 13940,
    14300, 14340, 14388, 14566, 14676, 14719, 14842, 14915, 14917, 14981, 15272,
    15346, 15375, 15413, 15692, 15947, 16415,
)


def comprobar():
    assert len(D) == 129 and tuple(sorted(set(D))) == D and D[-1] < V
    dif = {(a - b) % V for a in D for b in D if a != b}
    assert len(dif) == len(D) * (len(D) - 1) == V - 1

    A = tuple(x for x in D if x <= L)
    assert len(A) == 121 and A[:2] == (0, 1) and A[-2:] == (L - 2, L)
    lo, hi = A[-5] - (L - 3), A[4] + (L - 3)
    ventana = range(lo, hi + 1)
    periodicos = {x for x in ventana if x % V in D}
    assert periodicos - set(A) == {-98, 14981}
    conteo = Counter(a + b - c for a in A for b in A for c in A)
    minimo = min((conteo[x], x) for x in ventana if x not in periodicos)
    assert minimo == (45, 111)
    assert max(sum(y <= x <= y + L - 3 for x in periodicos) for y in periodicos) == 119

    B = A[5:] + D[121:125]
    assert len(B) == 120 and B[-1] - B[0] <= L - 3
    assert len(set(A) - set(B)) == 5
    assert len({y - x for x, y in combinations(B, 2)}) == 120 * 119 // 2
    radio = B[-1] - L
    assert radio == 458
    mayor = range(1-radio, L+radio)
    restantes = [x for x in mayor if x % V in D]
    assert min((conteo[x], x) for x in mayor if x % V not in D) == minimo
    assert min(y-x for x, y in zip(restantes, restantes[119:])) > L-3
    print(lo, hi, minimo, B[0], B[-1], B[-1] - B[0], radio)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    comprobar()
