module

public import Erdos160.Problema

@[expose] public section
namespace Erdos160.Solitario

def Solo (m : Nat) (c : Nat → Nat) (p : Nat) : Prop :=
  ∀ i, 1 ≤ i → i ≤ m → c i = c p → i = p

def Exclusion (m : Nat) : Prop :=
  ∀ c, Colorea m 7 c → ∀ p, 1 ≤ p → p ≤ m → ¬ Solo m c p

theorem terna : ∀ a ∈ List.range 7, ∀ b ∈ List.range 7,
    [a,b,b,b].eraseDups.length < 3 := by decide +kernel

set_option synthInstance.maxSize 512 in
theorem nuevo : ∀ z ∈ List.range 7, ∀ b ∈ List.range 7, ∀ c ∈ List.range 7,
    ∀ d ∈ List.range 7, b ≠ z → c ≠ z → d ≠ z → ¬ (b = c ∧ b = d) →
    3 ≤ [z,b,c,d].eraseDups.length := by decide +kernel

/-- Cuando falta un color, usarlo en el primer punto conserva todas las filas. -/
theorem aparece {m : Nat} {c : Nat → Nat} (he : Exclusion m) (hm : 1 ≤ m)
    (h : Colorea m 7 c) (z : Nat) (hz : z < 7) :
    ∃ i, 1 ≤ i ∧ i ≤ m ∧ c i = z := by
  apply Classical.byContradiction
  intro hn
  have falta (i : Nat) (a : 1 ≤ i) (b : i ≤ m) : c i ≠ z := fun e => hn ⟨i,a,b,e⟩
  let w := fun i => if i = 1 then z else c i
  have ok (i : Nat) (a : 1 ≤ i) (b : i ≤ m) : c i ∈ List.range 7 :=
    List.mem_range.mpr (h.1 i a b)
  have hw : Colorea m 7 w := by
    constructor
    · intro i a b
      unfold w
      split
      · exact hz
      · exact h.1 i a b
    · intro a d ha hd hb
      have r := h.2 a d ha hd hb
      simp only [w, ite_eq_right (by omega : a+d ≠ 1), ite_eq_right (by omega : a+2*d ≠ 1),
        ite_eq_right (by omega : a+3*d ≠ 1)]
      split
      · apply nuevo _ (List.mem_range.mpr hz) _ (ok _ (by omega) (by omega))
          _ (ok _ (by omega) (by omega)) _ (ok _ (by omega) hb)
          (falta _ (by omega) (by omega)) (falta _ (by omega) (by omega)) (falta _ (by omega) hb)
        rintro ⟨e,f⟩
        rw [← e, ← f] at r
        exact Nat.not_lt_of_le r (terna _ (ok a ha (by omega)) _ (ok _ (by omega) (by omega)))
      · exact r
  apply he w hw 1 (by decide) hm
  intro i hi hj e
  by_cases a : i = 1
  · exact a
  · exact False.elim (falta i hi hj (by simpa only [w, ite_eq_left rfl, ite_eq_right a] using e))

theorem dos {m n s : Nat} {c : Nat → Nat} (he : Exclusion m) (hm : 1 ≤ m)
    (h : Colorea n 7 c) (hs : s+m ≤ n) (z : Nat) (hz : z < 7) :
    ∃ i j, 1 ≤ i ∧ i < j ∧ j ≤ m ∧ c (s+i) = z ∧ c (s+j) = z := by
  have ht : Colorea m 7 (fun i => c (s+i)) := by
    refine ⟨fun i a b => h.1 _ (by omega) (by omega), ?_⟩
    intro i d hi hd hb
    simpa only [Nat.add_assoc] using h.2 (s+i) d (by omega) hd (by omega)
  obtain ⟨i,hi,hb,eq⟩ := aparece he hm ht z hz
  apply Classical.byContradiction
  intro hn
  apply he _ ht i hi hb
  intro j hj hj' e
  have eq' : c (s+j) = z := e.trans eq
  by_cases a : j < i
  · exact False.elim (hn ⟨j,i,hj,a,by omega,eq',eq⟩)
  by_cases b : i < j
  · exact False.elim (hn ⟨i,j,hi,b,hj',eq,eq'⟩)
  omega

#print axioms aparece
#print axioms dos
end Erdos160.Solitario
