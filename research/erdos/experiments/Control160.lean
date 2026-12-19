module

/- Ejemplo de progression-replay, iis:2612.01264. Véase la ficha 0160. -/

@[expose] public section

namespace Erdos160

abbrev Valida (n colores : Nat) (c : List Nat) : Prop :=
  c.length = n ∧ (∀ x ∈ c, x < colores) ∧
  ∀ d ∈ List.range n, 0 < d → ∀ a ∈ List.range (n - 3*d),
    3 ≤ [c[a]!, c[a+d]!, c[a+2*d]!, c[a+3*d]!].eraseDups.length

def ejemplo : List Nat :=
  [0, 1, 2, 0, 2, 1, 3, 4, 4, 5, 0, 6, 0, 4, 6, 6, 2, 1, 2, 5, 4, 6, 5, 3, 3, 0,
   5, 0, 1, 6, 3, 3, 1, 2, 6, 4, 4, 1, 2, 2, 6, 4, 6, 0, 5, 4, 0, 5, 6, 5, 3, 3,
   1, 2, 3, 3, 0, 5, 5, 4, 1, 1, 2, 5, 3, 2, 2, 4, 0, 1, 6, 1, 4, 6, 4, 2, 3, 0]

theorem sieteEn78 : ∃ c, Valida 78 7 c := by
  refine ⟨ejemplo, ?_⟩
  decide +kernel

theorem ochoEn79 : ∃ c, Valida 79 8 c := by
  refine ⟨7 :: ejemplo, ?_⟩
  decide +kernel

example : ¬ Valida 79 7 (ejemplo ++ [5]) := by decide +kernel
example : ¬ Valida 79 7 (7 :: ejemplo) := by decide +kernel

#print axioms sieteEn78
#print axioms ochoEn79

end Erdos160
