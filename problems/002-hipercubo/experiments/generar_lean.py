"""Escribe lean/Hipercubo/Aristas.lean a partir de la lista de Bil812. Salida determinista."""
from pathlib import Path

from mitades import comprobar

raiz = Path(__file__).parent
aristas = sorted(tuple(sorted(map(int, linea.split())))
                 for linea in (raiz / "bil812/edges_q9_1532.txt").read_text().splitlines())
comprobar(aristas)
mascaras = [hex(sum(1 << u for u, v in aristas if v - u == 1 << i)) for i in range(9)]
filas = [", ".join(f"({u}, {v})" for u, v in aristas[k:k + 8]) for k in range(0, len(aristas), 8)]
texto = ("-- Generado por experiments/generar_lean.py a partir de experiments/bil812/edges_q9_1532.txt. No editar.\n"
         "namespace Hipercubo\n\n"
         "/-- Las 1532 aristas de Bil812, como (menor, mayor) y en orden creciente. -/\n"
         "def aristas : List (Nat × Nat) := [\n  " + ",\n  ".join(filas) + "]\n\n"
         "/-- Una máscara por dirección: el bit `u` indica la arista entre `u` y `u + 2^i`. -/\n"
         "def mascaras : List Nat := [\n  " + ",\n  ".join(mascaras) + "]\n\n"
         "end Hipercubo\n")
(raiz.parent / "lean/Hipercubo/Aristas.lean").write_text(texto)
print(f"{len(aristas)} aristas escritas")
