import Hipercubo.Comprobacion

/-! Pruebas para las listas de 1532. Ejecutar por separado del verificador general. -/

open Hipercubo

theorem control1532 : ∃ E, EsSolucion 1532 E := cotaVerificada
theorem noBasta : ¬ EsSolucion 1533 aristas := by
  rw [umbral]
  decide +kernel

example : ¬ EsSolucion 4 [(127, 255), (127, 383), (255, 511), (383, 511)] := by
  rw [caracterizacion (by decide)]
  simp [control]

example : ¬ EsSolucion 1 [(0, 3)] := by
  rw [caracterizacion (by decide)]
  decide +kernel

example : ¬ EsSolucion 2 [(0, 1), (0, 1)] := by
  intro h
  have := h.distintas
  simp at this

example : ¬ EsSolucion 1 [(0, 512)] := by
  rw [caracterizacion (by decide)]
  decide +kernel

#print axioms control1532
#print axioms noBasta
