module

public import Erdos11.Cola26

@[expose] public section
namespace Erdos11
open Std Lean.Grind OrderedRing

-- El resto de los impares desde 4001 se acota por 1/8000.
set_option maxHeartbeats 1500000 in
theorem cocientesCruces {r : Nat} (lo : 2 ≤ r) (hi : r ≤ 7) :
    0 < cotaConResto 125000 (r-1) ∧ (8*r+1)*cotaConResto 125000 (r-1) < 10^9 := by
  have tabla : ((List.range' 2 6).all fun j => decide
    (0 < cotaConResto 125000 (j-1) ∧ (8*j+1)*cotaConResto 125000 (j-1) < 10^9)) := by
    decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp tabla r (List.mem_range'_1.mpr ⟨lo, by omega⟩))

variable {K : Type} [CommRing K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K]
    [OrderedRing K]

/-- Un solo salto en m domina todos los saltos rivales después de m. -/
theorem dominaCiclo (F : Nat → K) (m : Nat) (l : List Nat)
    (indices : ∀ i ∈ l, m < i)
    (decrece : ∀ i > m, F i ≤ F (m+1))
    (pos : ∀ i ∈ l, 0 ≤ F (i+1))
    (cota : (List.replicate (l.length+1) (F (m+1))).sum < F m) :
    (l.map fun i => F i - F (i+1)).sum < F m - F (m+1) := by
  suffices h : (l.map fun i => F i - F (i+1)).sum ≤ (List.replicate l.length (F (m+1))).sum by
    rw [List.replicate_succ, List.sum_cons] at cota
    grind
  clear cota
  induction l with
  | nil => simp
  | cons i l ih =>
    have t := ih (fun j hj => indices j (List.mem_cons_of_mem _ hj))
      (fun j hj => pos j (List.mem_cons_of_mem _ hj))
    have := decrece i (indices i List.mem_cons_self)
    have := pos i List.mem_cons_self
    simp only [List.map_cons, List.sum_cons, List.length_cons, List.replicate_succ]
    grind

#print axioms cocientesCruces
#print axioms dominaCiclo
end Erdos11
