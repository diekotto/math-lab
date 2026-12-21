module

public import Erdos11.Optimo26

@[expose] public section
namespace Erdos11

def consecutivas7 (k : Nat) := histograma7 k (List.range' 1 k)

set_option maxHeartbeats 6000000 in
theorem datosEquilibrio :
    consecutivas7 42 =
      [420,0,1827,276,1044,108,0,840,1218,2928,1272,1020,72] ++ List.replicate 30 0 ∧
    consecutivas7 60 =
      [420,0,45,1950,18,324,918,0,0,0,840,120,1830,2316,660,972,612] ++ List.replicate 44 0 ∧
    consecutivas7 84 =
      [420,0,0,0,1659,336,0,192,876,192,0,0,0,0,840,0,658,1120,1988,712,632,648,624,128] ++
        List.replicate 61 0 := by
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem cotasEquilibrio :
    200*cota26 30 < 10^9 ∧ 300*cota26 43 < 10^9 ∧ 400*cota26 61 < 10^9 ∧
    72*200^2 + 1020*200 + 11025 < 78*200^2 ∧
    612*300^2 + 972*300 + 11025 < 616*300^2 ∧
    128*400^2 + 624*400 + 11025 < 130*400^2 := by
  decide +kernel

/-- Cada etiqueta que queda está en una de las salidas. Las que no llegan al
    máximo añaden al menos una unidad menos. -/
theorem salidasMaximas (xs : List Nat) (m : Nat) (h : ∀ x ∈ xs, x ≤ m+1) :
    xs.sum ≤ xs.length*m + (xs.filter (· == m+1)).length := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have le := h a (by simp)
    have hl := ih (fun x hx => h _ (by simp [hx]))
    rw [List.sum_cons, List.length_cons, Nat.succ_mul, List.filter_cons]
    split <;> simp_all only [beq_iff_eq, List.length_cons] <;> omega

/-- Una fila de 84 con una celda de 15 contiene al menos dos celdas de 15.
    Dos ya obligan a 130 resultados en el nivel máximo. -/
theorem fila84 (y z opuesta u v a b : Nat)
    (total : 15+y+z+opuesta = 84) (cap : opuesta ≤ 40) (hy : y ≤ 15) (hz : z ≤ 15)
    (hu : u ≤ 14) (hv : v ≤ 14) (ha : 69 ≤ u+14*3+a) (hb : 69 ≤ v+14*3+b) :
    (y = 15 ∨ z = 15) ∧ 130 ≤ 5*(a+b) := by
  omega

#print axioms datosEquilibrio
#print axioms cotasEquilibrio
#print axioms salidasMaximas
#print axioms fila84
end Erdos11
