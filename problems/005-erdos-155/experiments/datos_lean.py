"""Traslada los dos ficheros de datos a términos literales para el verificador de Lean."""

from contextlib import redirect_stdout
from io import StringIO

from intervalos import BASE, superiores, inferiores


def datos():
    print("""module
public import Erdos155.Catorce
public import Erdos155.Construccion

-- Generado con experiments/datos_lean.py.
@[expose] public section
namespace Erdos155

set_option Elab.async false
set_option maxRecDepth 8000
set_option maxHeartbeats 6000000
""")
    for linea, (m, d) in zip((BASE / "reglas.txt").read_text().splitlines(), superiores(), strict=True):
        marcas = linea.split(":")[1].strip().replace(" ", ",")
        print(f"theorem sup{m} : J {m} ≤ {d + 1} := construye {m} {d + 1}\n  [{marcas}] (by decide +kernel)\n")

    filas = [linea.split() for linea in (BASE / "pesos.txt").read_text().splitlines()]
    for m, l in inferiores():
        pesos = [(int(w), f) for w, f in filas if len(f) == m]
        escala = sum(w * int(f[0], 16) for w, f in pesos)
        print(f"private def filas{m} : List Fila := [")
        print(",\n".join(f"  ({w}, 0x{f})" for w, f in pesos) + "]")
        if m == 56:
            print("theorem inf56 : 2422 ≤ J 56 := cota56 filas56")
            print("  (by decide) (by decide +kernel) (by decide +kernel)\n")
            continue
        print(f"theorem inf{m} : {l + 1} ≤ J {m} := cotaDual {m} {escala} {l - 1} filas{m}")
        print("  (by decide) (by decide +kernel) (by decide +kernel)\n")
    print("end Erdos155")


if __name__ == "__main__":
    ruta = BASE.parent / "lean/Erdos155/Datos.lean"
    salida = StringIO()
    with redirect_stdout(salida):
        datos()
    ruta.write_text(salida.getvalue())
