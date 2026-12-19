"""Genera lean/Hipercubo/Aristas.lean a partir de Bil812 u otro testigo de Q9."""
import sys
from pathlib import Path

from mitades import comprobar

raiz = Path(__file__).parent
match sys.argv[1:]:
    case []:
        ruta = raiz / "bil812/edges_q9_1532.txt"
        esperadas = 1532
        fuente = " a partir de experiments/bil812/edges_q9_1532.txt"
        autor = " de Bil812"
    case [archivo, cantidad]:
        ruta = Path(archivo)
        esperadas = int(cantidad)
        fuente = autor = ""
    case _:
        raise SystemExit("Uso: python3 experiments/generar_lean.py [archivo cantidad]")

aristas = sorted(tuple(sorted(map(int, linea.split())))
                 for linea in ruta.read_text().splitlines())
comprobar(aristas, esperadas)
mascaras = [hex(sum(1 << u for u, v in aristas if v - u == 1 << i)) for i in range(9)]
filas = [", ".join(f"({u}, {v})" for u, v in aristas[k:k + 8]) for k in range(0, len(aristas), 8)]
texto = (f"-- Generado por experiments/generar_lean.py{fuente}. No editar.\n"
         "namespace Hipercubo\n\n"
         f"def declaradas : Nat := {esperadas}\n\n"
         f"/-- Las {esperadas} aristas{autor}, como (menor, mayor) y en orden creciente. -/\n"
         "def aristas : List (Nat × Nat) := [\n  " + ",\n  ".join(filas) + "]\n\n"
         "/-- Una máscara por dirección: el bit `u` indica la arista entre `u` y `u + 2^i`. -/\n"
         "def mascaras : List Nat := [\n  " + ",\n  ".join(mascaras) + "]\n\n"
         "end Hipercubo\n")
(raiz.parent / "lean/Hipercubo/Aristas.lean").write_text(texto)
print(f"{len(aristas)} aristas escritas")
