module

public import Erdos160.Seis

@[expose] public section
namespace Erdos160.Prescripcion

abbrev Patron := List (Nat × Nat)

def Datos (n : Nat) (p : Patron) : Prop :=
  ∀ t ∈ p, 1 ≤ t.1 ∧ t.1 ≤ n ∧ (t.2 = 5 ∨ t.2 = 6)

def Cumple (n k : Nat) (p : Patron) (c : Nat → Nat) : Prop :=
  Colorea n k c ∧ ∀ t ∈ p, c t.1 = t.2

def Admite (n k : Nat) (p : Patron) : Prop := ∃ c, Cumple n k p c

/-- El 5 y el 6 tienen nombre fijo. Los otros seis se introducen en este orden. -/
def pasos : List (Nat × Nat) := [(0,1),(1,2),(2,3),(3,4),(4,7)]

/-- La lista se guarda en orden inverso. La cola contiene los puntos ya visitados. -/
def Orden (c : Nat → Nat) : List Nat → Prop
  | [] => True
  | i::xs => Orden c xs ∧
    ∀ t ∈ pasos, c i = t.2 → ∃ j ∈ xs, c j = t.1

theorem previo {c : Nat → Nat} {xs : List Nat} (h : Orden c xs) {t : Nat × Nat}
    (ht : t ∈ pasos) (i : Nat) (hi : i ∈ xs) (hc : c i = t.2) : ∃ j ∈ xs, c j = t.1 := by
  induction xs with
  | nil => simp at hi
  | cons a xs ih =>
    rw [Orden] at h
    suffices ∃ j ∈ xs, c j = t.1 by
      obtain ⟨j,hj,hc⟩ := this
      exact ⟨j,List.mem_cons_of_mem _ hj,hc⟩
    rcases List.mem_cons.mp hi with rfl | h'
    · exact h.2 t ht hc
    · exact ih h.1 h'

theorem conservar {c e : Nat → Nat} {xs : List Nat} (h : Orden c xs)
    (eq : ∀ i ∈ xs, e i = c i) : Orden e xs := by
  induction xs with
  | nil => trivial
  | cons i xs ih =>
    rw [Orden] at h ⊢
    have cola (j : Nat) (hj : j ∈ xs) := eq j (List.mem_cons_of_mem _ hj)
    refine ⟨ih h.1 cola, ?_⟩
    intro t ht he
    rw [eq i (by simp)] at he
    obtain ⟨j,hj,hc⟩ := h.2 t ht he
    exact ⟨j,hj,(cola j hj).trans hc⟩

def permutar (a b x : Nat) := if x = a then b else if x = b then a else x

theorem normalizar {n k : Nat} {p : Patron} (hp : Datos n p) (ad : Admite n k p)
    (xs : List Nat) (hx : ∀ i ∈ xs, 1 ≤ i ∧ i ≤ n) : ∃ c, Cumple n k p c ∧ Orden c xs := by
  induction xs with
  | nil =>
    obtain ⟨c,hc⟩ := ad
    exact ⟨c,hc,trivial⟩
  | cons i xs ih =>
    obtain ⟨c,hc,ho⟩ := ih (fun j hj => hx j (List.mem_cons_of_mem _ hj))
    obtain ⟨hi,hi'⟩ := hx i List.mem_cons_self
    generalize hm : c i = m
    induction m using Nat.strongRecOn generalizing c with
    | ind m recu =>
      by_cases ok : ∀ t ∈ pasos, c i = t.2 → ∃ j ∈ xs, c j = t.1
      · exact ⟨c,hc,by rw [Orden]; exact ⟨ho,ok⟩⟩
      simp only [Classical.not_imp, Classical.not_forall] at ok
      obtain ⟨⟨a,b⟩,ht,hb,fuera⟩ := ok
      have propiedades : ∀ t ∈ pasos, t.1 < t.2 ∧ t.2 < 8 ∧
          t.1 ≠ 5 ∧ t.1 ≠ 6 ∧ t.2 ≠ 5 ∧ t.2 ≠ 6 := by decide +kernel
      obtain ⟨ab,h8,a5,a6,b5,b6⟩ := propiedades _ ht
      change c i = b at hb
      change a < b at ab
      change b < 8 at h8
      let g := permutar a b
      have inv : Function.LeftInverse g g := by
        intro x
        simp only [g,permutar]
        by_cases h : x = a <;> by_cases k : x = b <;> simp [h,k,Nat.ne_of_gt ab] <;> omega
      have fijo (j : Nat) (hj : j ∈ xs) : g (c j) = c j := by
        have ha : c j ≠ a := fun e => fuera ⟨j,hj,e⟩
        have ne : c j ≠ b := by
          intro e
          obtain ⟨k,hk,hck⟩ := previo ho ht j hj e
          exact fuera ⟨k,hk,hck⟩
        simp [g,permutar,ha,ne]
      have hk : b < k := hb ▸ hc.1.1 _ hi hi'
      have sigue : Cumple n k p (g ∘ c) := by
        refine ⟨⟨?_,?_⟩,?_⟩
        · intro j hj hn
          have := hc.1.1 j hj hn
          simp only [Function.comp_apply,g,permutar]
          split <;> (try split) <;> omega
        · intro j d hj hd hn
          have h := hc.1.2 j d hj hd hn
          rw [← Seis.renombrar g inv.injective] at h
          exact h
        · intro t h
          rw [Function.comp_apply,hc.2 _ h]
          rcases (hp _ h).2.2 with he | he <;> simp only [he,g,permutar] <;> split <;> (try split) <;> omega
      exact recu a (by omega) _ sigue (conservar ho fijo)
        (by simp [g,permutar,hb,Nat.ne_of_gt ab])

#print axioms normalizar
end Erdos160.Prescripcion
