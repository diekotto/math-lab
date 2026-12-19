module

public import Erdos160.Controles

@[expose] public section
namespace Erdos160

def otra : List Nat :=
  [5, 5, 6, 2, 2, 4, 1, 0, 4, 2, 1, 2, 3, 3, 0, 4, 1, 5, 4, 5, 0, 6, 0, 2,
   3, 3, 6, 1, 3, 3, 5, 2, 5, 1, 6, 5, 4, 4, 2, 5, 2, 0, 5, 4, 0, 0, 6, 1,
   2, 6, 2, 0, 1, 3, 6, 3, 1, 6, 1, 5, 4, 4, 0, 1, 3, 4, 2, 6, 4, 0, 5, 6,
   1, 5, 3, 0, 2, 2, 5]

/-- Una selección de progresiones, identificadas por comienzo y salto. -/
def Admite (P : Nat → Nat → Prop) : Prop :=
  ∃ c : Nat → Nat, (∀ i, 1 ≤ i → i ≤ 79 → c i < 7) ∧
    ∀ a d, 1 ≤ a → 1 ≤ d → a + 3*d ≤ 79 → P a d →
      3 ≤ [c a, c (a+d), c (a+2*d), c (a+3*d)].eraseDups.length

theorem otraExacta :
    (∀ i, 1 ≤ i → i ≤ 79 → pintar otra i < 7) ∧
    ∀ a d, 1 ≤ a → 1 ≤ d → a + 3*d ≤ 79 →
      ([pintar otra a, pintar otra (a+d), pintar otra (a+2*d),
        pintar otra (a+3*d)].eraseDups.length < 3 ↔ a = 53 ∧ d = 2) := by
  have verificada : Prueba 79 7 otra (53,2) := by decide +kernel
  obtain ⟨hc, hp⟩ := desdeListaSalvo verificada
  refine ⟨hc, ?_⟩
  intro a d ha hd had
  constructor
  · intro hm
    exact Prod.mk.inj ((hp a d ha hd had).resolve_right (Nat.not_le.mpr hm))
  · rintro ⟨rfl, rfl⟩
    decide +kernel

theorem necesaria {P : Nat → Nat → Prop} (h : ¬ Admite P)
    {a d : Nat} (w : List Nat) (hw : Prueba 79 7 w (a,d)) : P a d := by
  obtain ⟨hc, hp⟩ := desdeListaSalvo hw
  apply Classical.byContradiction
  intro falta
  apply h
  refine ⟨pintar w, hc, ?_⟩
  intro i j hi hj hij hpij
  rcases hp i j hi hj hij with heq | h3
  · obtain ⟨rfl,rfl⟩ := Prod.mk.inj heq
    exact (falta hpij).elim
  · exact h3

theorem cuatroNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 :=
  ⟨necesaria h casi (by decide +kernel),
   necesaria h casi.reverse (by decide +kernel),
   necesaria h otra (by decide +kernel),
   necesaria h otra.reverse (by decide +kernel)⟩

#print axioms otraExacta
#print axioms necesaria
#print axioms cuatroNecesarias

end Erdos160
