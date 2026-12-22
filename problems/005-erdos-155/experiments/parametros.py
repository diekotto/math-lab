"""Un primo con valoración dos en la norma y dos raíces distintas de orden 23."""

def determinante(m):
    divisor = 1
    for i, fila in enumerate(m[:-1]):
        pivote = fila[i]
        assert pivote
        for otra in m[i+1:]:
            for j in range(i+1, len(fila)):
                x = pivote*otra[j] - otra[i]*fila[j]
                assert x%divisor == 0
                otra[j] = x//divisor
        divisor = pivote
    return m[-1][-1]


def comprobar():
    P = (1 << 11) + (1 << 7) + (1 << 6) + (1 << 5) + 1
    M = (P << 2) ^ P
    d = 2*(2**11-1)
    r, p = 23, 461
    a = 1
    D = [0]*r
    for i in range(d):
        D[i%r] += 12 - i%2 - (a.bit_length()-1)
        a = (a ^ (M if a%2 else 0)) >> 1
        assert (a == 1) == (i+1 == d)
    raices = [x for x in range(2, p) if pow(x,r,p) == 1
              and sum(c*pow(x,i,p) for i,c in enumerate(D))%p == 0]
    # En la columna j reducimos X^j D primero por X^23-1 y luego por Phi_23.
    norma = abs(determinante([[D[i-j]-D[r-1-j] for j in range(r-1)]
                              for i in range(r-1)]))
    assert raices == [167, 359] and norma%p**2 == 0 and norma%p**3
    print(D)
    print(raices, norma)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    comprobar()
