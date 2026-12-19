module

public import Erdos160.Problema

@[expose] public section
namespace Erdos160

/-- progression-replay, iis:2612.01264. -/
def publicada : List Nat :=
  [0, 1, 2, 0, 2, 1, 3, 4, 4, 5, 0, 6, 0, 4, 6, 6, 2, 1, 2, 5, 4, 6, 5, 3,
   3, 0, 5, 0, 1, 6, 3, 3, 1, 2, 6, 4, 4, 1, 2, 2, 6, 4, 6, 0, 5, 4, 0, 5,
   6, 5, 3, 3, 1, 2, 3, 3, 0, 5, 5, 4, 1, 1, 2, 5, 3, 2, 2, 4, 0, 1, 6, 1,
   4, 6, 4, 2, 3, 0]

def casi : List Nat :=
  [3, 4, 0, 2, 3, 2, 1, 5, 2, 1, 2, 5, 6, 6, 0, 4, 0, 3, 5, 6, 1, 4, 5, 4,
   0, 1, 1, 3, 4, 3, 2, 2, 4, 0, 5, 5, 2, 0, 2, 3, 6, 5, 3, 5, 6, 1, 4, 6,
   4, 0, 1, 1, 3, 0, 3, 2, 2, 4, 6, 6, 0, 2, 5, 2, 3, 4, 6, 3, 6, 1, 4, 4,
   0, 5, 5, 2, 1, 5, 5]

theorem sieteEn78 : ∃ c, Colorea 78 7 c :=
  ⟨pintar publicada, desdeLista (by decide +kernel)⟩

theorem ochoEn79 : ∃ c, Colorea 79 8 c :=
  ⟨pintar (7 :: publicada), desdeLista (by decide +kernel)⟩

theorem casiExacta :
    (∀ i, 1 ≤ i → i ≤ 79 → pintar casi i < 7) ∧
    ∀ a d, 1 ≤ a → 1 ≤ d → a + 3*d ≤ 79 →
      ([pintar casi a, pintar casi (a+d), pintar casi (a+2*d),
        pintar casi (a+3*d)].eraseDups.length < 3 ↔ a = 2 ∧ d = 25) := by
  have verificada : Prueba 79 7 casi (2,25) := by decide +kernel
  obtain ⟨hc, hp⟩ := desdeListaSalvo verificada
  refine ⟨hc, ?_⟩
  intro a d ha hd had
  constructor
  · intro hm
    exact Prod.mk.inj ((hp a d ha hd had).resolve_right (Nat.not_le.mpr hm))
  · rintro ⟨rfl, rfl⟩
    decide +kernel

theorem casiNoVale : ¬ Colorea 79 7 (pintar casi) := by
  intro h
  exact Nat.not_lt.mpr (h.2 2 25 (by decide) (by decide) (by decide))
    ((casiExacta.2 2 25 (by decide) (by decide) (by decide)).mpr ⟨rfl,rfl⟩)

#print axioms sieteEn78
#print axioms ochoEn79
#print axioms casiExacta
#print axioms casiNoVale

end Erdos160
