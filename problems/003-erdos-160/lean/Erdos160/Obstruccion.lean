module

public import Erdos160.SinUnPunto
public import Erdos160.Ternas

@[expose] public section
namespace Erdos160

/-- Each pair (a,d) denotes the ordinary row with start a and positive step d.
Any family that rules out seven colours has at least 515 distinct rows,
uses every position and contains the sixteen displayed rows. -/
theorem obstruccion (rs : List (Nat × Nat))
    (hr : ∀ r ∈ rs, 1 ≤ r.1 ∧ 1 ≤ r.2 ∧ r.1+3*r.2 ≤ 79)
    (h : ¬ ∃ c : Nat → Nat, (∀ i, 1 ≤ i → i ≤ 79 → c i < 7) ∧
      ∀ a d, (a,d) ∈ rs →
        3 ≤ [c a, c (a+d), c (a+2*d), c (a+3*d)].eraseDups.length) :
    515 ≤ rs.eraseDups.length ∧
    (∀ i, 1 ≤ i → i ≤ 79 → ∃ a d, (a,d) ∈ rs ∧ i ∈ [a, a+d, a+2*d, a+3*d]) ∧
    (∀ r ∈ [(2,25),(3,25),(53,2),(21,2),(61,1),(16,1),
            (32,1),(45,1),(46,1),(31,1),(14,18),(12,18),
            (14,17),(15,17),(40,7),(19,7)], r ∈ rs) := by
  have imposible : ¬ Admite (fun a d => (a,d) ∈ rs) := by
    rintro ⟨c, hc, ok⟩
    apply h
    refine ⟨c,hc,?_⟩
    intro a d ha
    obtain ⟨h₁,h₂,h₃⟩ := hr _ ha
    exact ok a d h₁ h₂ h₃ ha
  refine ⟨?_,?_,?_⟩
  · apply Nat.le_of_not_gt
    intro corta
    have hu := Grupos.subfamilias rs.eraseDups (by omega)
      (fun r hmem => hr r (List.mem_eraseDups.mp hmem))
    exact imposible (by simpa only [List.mem_eraseDups] using hu)
  · intro i h₁ h₂
    apply Classical.byContradiction
    intro falta
    apply imposible
    obtain ⟨c,hc,ok⟩ := sinUnPunto i h₁ h₂
    refine ⟨c,hc,?_⟩
    intro a d ha hd hf hmem
    have hi : i ∉ [a, a+d, a+2*d, a+3*d] := fun hm => falta ⟨a,d,hmem,hm⟩
    simp only [List.mem_cons, List.not_mem_nil, or_false, not_or] at hi
    exact ok a d ha hd hf (Ne.symm hi.1) (Ne.symm hi.2.1)
      (Ne.symm hi.2.2.1) (Ne.symm hi.2.2.2)
  · simpa only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
      using dieciseisNecesarias imposible

#print axioms obstruccion

end Erdos160
