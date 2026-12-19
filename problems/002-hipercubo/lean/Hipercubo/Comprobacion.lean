import Hipercubo.Aristas
import Hipercubo.Solucion

/-! Comprobación de las aristas de Q9 con el núcleo de Lean, sin `native_decide`. -/

namespace Hipercubo

theorem longitud : aristas.length = declaradas := by decide +kernel
theorem formada : bienFormada aristas = true := by decide +kernel
theorem ordenada : creciente aristas = true := by decide +kernel
theorem coherentes : (List.range 9).map (mascaraDe aristas) = mascaras := by decide +kernel
theorem libre : sinCuadrados mascaras = true := by decide +kernel

theorem listaLibre : sinCuadrados ((List.range 9).map (mascaraDe aristas)) = true := by
  rw [coherentes, libre]

theorem testigo : EsSolucion declaradas aristas :=
  certificar (Nat.le_of_eq longitud.symm) formada ordenada listaLibre

theorem cotaVerificada : ∃ E, EsSolucion declaradas E := ⟨aristas, testigo⟩

/-- El umbral fijo de la ruta A se aplica a esta lista ya verificada. -/
theorem umbral : EsSolucion 1533 aristas ↔ 1533 ≤ declaradas := by
  constructor
  · intro h
    exact longitud ▸ h.cantidad
  · intro h
    exact { testigo with cantidad := Nat.le_trans h testigo.cantidad }

/-- El cuadrado de base 127 en las direcciones 7 y 8 llega al vértice 511. -/
theorem control : sinCuadrados ((List.range 9).map
    (mascaraDe [(127, 255), (127, 383), (255, 511), (383, 511)])) = false := by
  decide +kernel

#print axioms longitud
#print axioms formada
#print axioms ordenada
#print axioms coherentes
#print axioms libre
#print axioms listaLibre
#print axioms testigo
#print axioms cotaVerificada
#print axioms umbral
#print axioms control

end Hipercubo
