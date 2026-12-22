"""Certifica colisiones comunes a varios cortes con el mismo desplazamiento."""

from itertools import combinations

from periodica import ruzsa


def bloquea(a):
    m, largo = len(a), a[-1]
    assert a[:2] == [0, 1] and a[-2] == largo-2 and m >= 15
    c = m//5
    h = max(y-x-3 for x, y in zip(a, a[2:]))

    def comunes(u, v, limite):
        dentro = {y-x for b in (u, v) for x, y in combinations(b, 2)}
        quedan = set(range(1, limite+1))
        for x in u:
            for y in reversed(v):
                quedan = {j for j in quedan if largo+j+x-y not in dentro}
                if not quedan:
                    return True
        return False

    assert comunes(a[:1], a[c:], a[2]-3)
    assert comunes(a[:2], a[c:], h)
    assert comunes(a[:c], a[-c:], h)
    assert comunes(a[:-c], a[-2:], h)
    assert comunes(a[:-c], a[-1:], largo-a[-3]-3)
    print(m, h, sum(y-x-3 for x, y in zip(a, a[2:])))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    for p, g, m in [(199, 149, 185), (499, 349, 481), (1049, 675, 983),
                    (1171, 1057, 1127), (1229, 773, 1134), (1307, 481, 1153)]:
        bloquea(ruzsa(p, g, True)[:m])
