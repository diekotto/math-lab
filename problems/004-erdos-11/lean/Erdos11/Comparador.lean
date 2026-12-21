module

public import Std

@[expose] public section
namespace Erdos11
open Std Lean.Grind OrderedRing

theorem redondeo (x d : Nat) (hd : 0 < d) :
    x ≤ (x+d-1)/d*d ∧ (x+d-1)/d*d < x+d := by
  have := Nat.mod_lt (x+d-1) hd
  have eq := Nat.div_add_mod (x+d-1) d
  rw [Nat.mul_comm] at eq
  omega

private theorem asignaciones (extras : List Nat) :
    extras.sum + 1 ≤ (extras.map (·+1)).prod ∧
    (extras.sum ≤ 1 → (extras.map (·+1)).prod = extras.sum + 1) := by
  induction extras with
  | nil => simp
  | cons x xs ih =>
    simp only [List.sum_cons, List.map_cons, List.prod_cons]
    obtain ⟨le, eq⟩ := ih
    constructor
    · have h := Nat.mul_le_mul_left x (Nat.le_trans (Nat.succ_pos _) le)
      rw [Nat.succ_mul]
      omega
    · intro h
      rw [eq (by omega)]
      rcases (show x = 0 ∨ xs.sum = 0 by omega) with z | z <;> simp [z]

/-- Dado un fallo completo, cada entrada cuenta los golpes extra de una etiqueta. -/
theorem golpes (extras : List Nat) :
    let e := extras.sum
    let c := (extras.map (·+1)).prod
    2*c ≤ 2 + c*e ∧ 4 + 3*c*e ≤ 4*c + c*e*e := by
  obtain ⟨le, eq⟩ := asignaciones extras
  dsimp only
  by_cases h : extras.sum ≤ 1
  · rw [eq h]
    rcases (show extras.sum = 0 ∨ extras.sum = 1 by omega) with z|z <;> rw [z] <;> decide
  · let c := (extras.map (·+1)).prod
    have a := Nat.mul_le_mul_left c (show 2 ≤ extras.sum by omega)
    have b : 3*extras.sum ≤ 2 + extras.sum*extras.sum := by
      obtain ⟨t, ht⟩ := Nat.exists_eq_add_of_le (show 2 ≤ extras.sum by omega)
      rw [ht]
      grind
    have aux := Nat.mul_le_mul_left c b
    change 2*c ≤ 2 + c*extras.sum ∧ 4 + 3*c*extras.sum ≤ 4*c + c*extras.sum*extras.sum
    change extras.sum + 1 ≤ c at le
    grind

variable {K : Type} [CommRing K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K]
    [OrderedRing K]

/-- Para un primo, z = p², i = m-1, g = Gᵢ, t = Gᵢ₋₁ y f = Fᵢ. -/
theorem terminoCociente {z i f g t u c : K} (hi : 0 ≤ i) (hg : 0 ≤ g)
    (hu : 0 < u) (hc : 0 ≤ c) (anterior : g ≤ u*t)
    (total : z*f = (z-i)*g + i*t) (cota : u ≤ c*(z*u+i*(1-u))) :
    g ≤ c*(z*f) := by
  have paso : g*u ≤ c*(z*f)*u := by
    calc
      _ ≤ g*(c*(z*u+i*(1-u))) := mul_le_mul_of_nonneg_left cota hg
      _ = c*((z-i)*g*u+i*g) := by grind
      _ ≤ c*((z-i)*g*u+i*(u*t)) := mul_le_mul_of_nonneg_left
        (OrderedAdd.add_le_add (le_refl _) (mul_le_mul_of_nonneg_left anterior hi)) hc
      _ = _ := by rw [total]; grind
  apply Classical.byContradiction
  intro no
  have lt : c*(z*f) < g := by grind
  have := mul_lt_mul_of_pos_right lt hu
  grind

/-- Suma con pesos F_m, F_{m+1}, ... y coeficientes en orden de m creciente. -/
def ponderada (F : Nat → K) (m : Nat) : List K → K
  | [] => 0
  | x :: xs => x * F m + ponderada F (m+1) xs

/-- Se aplica a las diferencias de momentos con pesos estrictamente positivos. -/
theorem domina {F : Nat → K} (pos : ∀ i, 0 < F i) (m : Nat) (xs : List K)
    (h : ∀ x ∈ xs, 0 ≤ x) :
    0 ≤ ponderada F m xs ∧ ((∃ x ∈ xs, 0 < x) → 0 < ponderada F m xs) := by
  induction xs generalizing m with
  | nil => simp [ponderada]
  | cons x xs ih =>
    obtain ⟨le, lt⟩ := ih (m+1) (fun y hy => h y (List.mem_cons_of_mem _ hy))
    have a := mul_nonneg (h x List.mem_cons_self) (le_of_lt (pos m))
    rw [ponderada]
    constructor
    · have := OrderedAdd.add_le_add a le
      rwa [Semiring.add_zero] at this
    · rintro ⟨y, mem, hy⟩
      rcases List.mem_cons.mp mem with rfl | mem
      · have := mul_pos hy (pos m)
        grind
      · have := lt ⟨y, mem, hy⟩
        grind

section
variable [DecidableLE K]

def extremos (u : Nat → K) (m : Nat) : List K → K × K
  | [] => (0, 0)
  | x :: xs =>
    let (a, b) := extremos u (m+1) xs
    (x + (if a ≤ 0 then u (m+1)*a else 0), x + (if 0 ≤ b then u (m+1)*b else 0))

/-- La suma está entre los extremos calculados, multiplicados por F_m. -/
theorem encierra {F u : Nat → K} (positivo : ∀ i, 0 ≤ F i)
    (cota : ∀ i, F (i+1) ≤ u (i+1) * F i) (m : Nat) (xs : List K) :
    (extremos u m xs).1 * F m ≤ ponderada F m xs ∧
    ponderada F m xs ≤ (extremos u m xs).2 * F m := by
  induction xs generalizing m with
  | nil => simp only [extremos, ponderada, Semiring.zero_mul, le_refl, and_self]
  | cons x xs ih =>
    obtain ⟨inf, sup⟩ := ih (m+1)
    simp only [extremos, ponderada, Semiring.right_distrib]
    constructor
    · apply OrderedAdd.add_le_add (le_refl _)
      refine le_trans ?_ inf
      split
      · rw [CommSemiring.mul_comm (u _), Semiring.mul_assoc]
        exact mul_le_mul_of_nonpos_left (cota m) (by assumption)
      · rw [Semiring.zero_mul]
        exact mul_nonneg (le_of_not_ge (by assumption)) (positivo _)
    · apply OrderedAdd.add_le_add (le_refl _)
      refine le_trans sup ?_
      split
      · rw [CommSemiring.mul_comm (u _), Semiring.mul_assoc]
        exact mul_le_mul_of_nonneg_left (cota m) (by assumption)
      · rw [Semiring.zero_mul]
        exact mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge (by assumption)) (positivo _)

theorem signo {F u : Nat → K} (positivo : ∀ i, 0 ≤ F i)
    (cota : ∀ i, F (i+1) ≤ u (i+1) * F i) (m : Nat) (pos : 0 < F m) (xs : List K) :
    ((extremos u m xs).2 < 0 → ponderada F m xs < 0) ∧
    (0 < (extremos u m xs).1 → 0 < ponderada F m xs) := by
  obtain ⟨inf, sup⟩ := encierra positivo cota m xs
  exact ⟨fun h => lt_of_le_of_lt sup (mul_neg_of_neg_of_pos h pos),
         fun h => lt_of_lt_of_le (mul_pos h pos) inf⟩

end

def costeA (F : Nat → K) :=
  ponderada F 17 [106, 792, 2282, 2986, 1226, 435, 1224, 1554, 420]

def costeR (F : Nat → K) :=
  ponderada F 16 [1, 97, 812, 2266, 2989, 1221, 453, 1206, 1560, 420]

theorem comparacion25 (F : Nat → K) (pos : 0 < F 17) (noNeg : 0 ≤ F 25)
    (paso : 140 * F 17 < F 16) (cota : ∀ i, 17 ≤ i → i < 25 → 149 * F (i+1) ≤ F i) :
    costeA F < 112 * F 17 ∧ 237 * F 17 < costeR F ∧ 100 * costeA F < 46 * costeR F := by
  have h17 := cota 17 (by decide) (by decide)
  have h18 := cota 18 (by decide) (by decide)
  have h19 := cota 19 (by decide) (by decide)
  have h20 := cota 20 (by decide) (by decide)
  have h21 := cota 21 (by decide) (by decide)
  have h22 := cota 22 (by decide) (by decide)
  have h23 := cota 23 (by decide) (by decide)
  have h24 := cota 24 (by decide) (by decide)
  simp only [costeA, costeR, ponderada]
  grind

#print axioms redondeo
#print axioms golpes
#print axioms terminoCociente
#print axioms domina
#print axioms encierra
#print axioms signo
#print axioms comparacion25
end Erdos11
