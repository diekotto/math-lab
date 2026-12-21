module

public import Erdos11.Cola26
public import Erdos11.Comparador

@[expose] public section
namespace Erdos11
open Std Lean.Grind OrderedRing

set_option maxHeartbeats 3500000 in
theorem cocientes43 (m : Nat) (hm : m ≤ 43) :
    0 < cota26 m ∧ cota26 m ≤ 10^9 ∧ (17 ≤ m → 140*cota26 m < 10^9) ∧
      (27 ≤ m → 200*cota26 m < 10^9) := by
  have tabla : ((List.range 44).all fun i => decide (0 < cota26 i ∧ cota26 i ≤ 10^9 ∧
      (17 ≤ i → 140*cota26 i < 10^9) ∧ (27 ≤ i → 200*cota26 i < 10^9))) = true := by
    decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp tabla m (List.mem_range.mpr (by omega)))

variable {K : Type} [CommRing K]

-- De mayor a menor número de eliminados, empezando en a = 0.
def puntos (t a : K) : List K → List K
  | [] => []
  | x :: xs => (x+t*a) :: puntos t (x+t*a) xs

/-- Se toma F = 0 en el primer índice fuera de la tabla. -/
theorem transformaPuntos (F : Nat → K) (m : Nat) (t a : K) (xs : List K)
    (fin : F (m+xs.length) = 0) :
    ponderada F m xs + (t*a)*F m =
      ponderada (fun i => F i-t*F (i+1)) m (puntos t a xs) := by
  induction xs generalizing a m with
  | nil =>
    simp only [List.length_nil, Nat.add_zero] at fin
    rw [puntos, ponderada, ponderada, fin]
    grind
  | cons x xs ih =>
    have e : m+1+xs.length = m+(x::xs).length := by simp; omega
    rw [puntos, ponderada, ponderada, ← ih (m+1) (x+t*a) (by rwa [e])]
    grind

variable [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

theorem dominaPuntos (F : Nat → K) (m : Nat) (t : K) (xs : List K)
    (pos : ∀ i, 0 < F i) (razon : ∀ i, m ≤ i → i+1 < m+xs.length → t*F (i+1) < F i)
    (h : ∀ x ∈ puntos t 0 xs, 0 ≤ x) :
    0 ≤ ponderada F m xs ∧ ((∃ x ∈ puntos t 0 xs, 0 < x) → 0 < ponderada F m xs) := by
  let G (i : Nat) := if i < m+xs.length then F i else 0
  let H (i : Nat) := if m ≤ i ∧ i < m+xs.length then G i-t*G (i+1) else F i
  have positivo (i : Nat) : 0 < H i := by
    unfold H
    split
    · rename_i e
      by_cases lt : i+1 < m+xs.length
      · simp only [G, ite_eq_left e.2, ite_eq_left lt]
        have := razon i e.1 lt
        grind
      · simp [G, e.2, lt]
        have := pos i
        grind
    · exact pos i
  have acota (l : List K) (i : Nat) (A B : Nat → K)
      (ig : ∀ j, i ≤ j → j < i+l.length → A j = B j) :
      ponderada A i l = ponderada B i l := by
    induction l generalizing i with
    | nil => rfl
    | cons x l ih =>
      rw [ponderada, ponderada, ig i (by omega) (by simp)]
      rw [ih (i+1) (fun j lo hi => ig j (by omega) (by simp; omega))]
  have lon : ∀ (l : List K) a, (puntos t a l).length = l.length := by
    intro l
    induction l with
    | nil => simp [puntos]
    | cons x l ih => simp [puntos, ih]
  have identidad : ponderada F m xs = ponderada H m (puntos t 0 xs) := by
    rw [← acota xs m G F (fun j _ hi => ite_eq_left hi)]
    rw [← acota (puntos t 0 xs) m (fun i => G i-t*G (i+1)) H (by
      intro j lo hi
      rw [lon] at hi
      exact (ite_eq_left ⟨lo,hi⟩).symm)]
    have fin : G (m+xs.length) = 0 := ite_eq_right (by omega)
    rw [← transformaPuntos G m t 0 xs fin]
    grind
  rw [identidad]
  exact domina positivo m _ h

#print axioms cocientes43
#print axioms transformaPuntos
#print axioms dominaPuntos
end Erdos11
