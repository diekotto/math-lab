module

@[expose] public section
namespace Erdos160

/-- La posición 1 es el primer número coloreado. -/
def Colorea (n k : Nat) (c : Nat → Nat) : Prop :=
  (∀ i, 1 ≤ i → i ≤ n → c i < k) ∧
  ∀ a d, 1 ≤ a → 1 ≤ d → a + 3*d ≤ n →
    3 ≤ [c a, c (a+d), c (a+2*d), c (a+3*d)].eraseDups.length

def Objetivo : Prop := ∃ c, Colorea 79 7 c

/-- Posiciones de una lista desde cero. El salto y el comienzo se dan desde uno. -/
abbrev Prueba (n k : Nat) (w : List Nat) (excepcion : Nat × Nat := (0,0)) : Prop :=
  w.length = n ∧ (∀ x ∈ w, x < k) ∧
  ∀ d ∈ List.range n, 0 < d → ∀ i ∈ List.range (n - 3*d),
    (i+1,d) = excepcion ∨
    3 ≤ [w[i]!, w[i+d]!, w[i+2*d]!, w[i+3*d]!].eraseDups.length

def pintar (w : List Nat) (i : Nat) : Nat := w[i-1]!

theorem desdeListaSalvo {n k : Nat} {w : List Nat} {e : Nat × Nat} (h : Prueba n k w e) :
    (∀ i, 1 ≤ i → i ≤ n → pintar w i < k) ∧
    ∀ a d, 1 ≤ a → 1 ≤ d → a + 3*d ≤ n →
      (a,d) = e ∨
      3 ≤ [pintar w a, pintar w (a+d), pintar w (a+2*d), pintar w (a+3*d)].eraseDups.length := by
  obtain ⟨hl, hc, hp⟩ := h
  constructor
  · intro i hi hin
    have hlt : i-1 < w.length := by omega
    unfold pintar
    rw [getElem!_pos w (i-1) hlt]
    exact hc _ (List.getElem_mem hlt)
  · intro a d ha hd had
    have r := hp d (List.mem_range.mpr (by omega)) hd (a-1) (List.mem_range.mpr (by omega))
    rw [show a-1+1 = a by omega] at r
    unfold pintar
    rw [show a+d-1 = a-1+d by omega, show a+2*d-1 = a-1+2*d by omega,
        show a+3*d-1 = a-1+3*d by omega]
    exact r

theorem desdeLista {n k : Nat} {w : List Nat} (h : Prueba n k w) :
    Colorea n k (pintar w) := by
  obtain ⟨hc, hp⟩ := desdeListaSalvo h
  exact ⟨hc, fun a d ha hd had => (hp a d ha hd had).resolve_left (by simp [Nat.ne_of_gt hd])⟩

theorem equivalencia (n k : Nat) :
    (∃ c, Colorea n k c) ↔ ∃ w, Prueba n k w := by
  constructor
  · rintro ⟨c, hc, hp⟩
    let w := (List.range n).map (fun i => c (i+1))
    have lee (i : Nat) (hi : i < n) : w[i]! = c (i+1) := by
      rw [getElem!_pos w i (by simp [w, hi])]
      simp [w]
    refine ⟨w, by simp [w], ?_, ?_⟩
    · intro x hx
      obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hx
      exact hc _ (by omega) (List.mem_range.mp hi)
    · intro d _ hd i hi
      have h := List.mem_range.mp hi
      right
      rw [lee i (by omega), lee (i+d) (by omega), lee (i+2*d) (by omega),
          lee (i+3*d) (by omega), show i+d+1 = i+1+d by omega,
          show i+2*d+1 = i+1+2*d by omega, show i+3*d+1 = i+1+3*d by omega]
      exact hp (i+1) d (by omega) hd (by omega)
  · rintro ⟨w, hw⟩
    exact ⟨pintar w, desdeLista hw⟩

#print axioms desdeListaSalvo
#print axioms desdeLista
#print axioms equivalencia

end Erdos160
