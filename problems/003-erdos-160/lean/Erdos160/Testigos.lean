module

public import Erdos160.Orden

@[expose] public section
namespace Erdos160.Prescripcion

def leer (n w i : Nat) := w / 10^(n-i) % 10

abbrev Test (n k w : Nat) (p : Patron) : Prop :=
  (∀ j ∈ List.range n, leer n w (j+1) < k) ∧
  (∀ t ∈ p, leer n w t.1 = t.2) ∧
  ∀ r ∈ List.range (n/3), ∀ j ∈ List.range (n-3*(r+1)),
    let a := j+1
    let d := r+1
    let c := leer n w
    3 ≤ [c a,c (a+d),c (a+2*d),c (a+3*d)].eraseDups.length

theorem aplicar {n k w : Nat} {p : Patron} (h : Test n k w p) : Admite n k p := by
  refine ⟨leer n w,⟨?_,?_⟩,h.2.1⟩
  · intro j hj hj'
    have := h.1 (j-1) (List.mem_range.mpr (by omega))
    rwa [show j-1+1 = j by omega] at this
  · intro a d ha hd hb
    have := h.2.2 (d-1) (List.mem_range.mpr (by omega)) (a-1) (List.mem_range.mpr (by omega))
    rwa [show d-1+1 = d by omega, show a-1+1 = a by omega] at this

theorem reducir {m n k u : Nat} {p q : Patron} (h : Admite n k p) (hm : m ≤ n) (hu : k ≤ u)
    (hq : ∀ t ∈ q, t ∈ p) : Admite m u q := by
  obtain ⟨c,⟨col,fil⟩,f⟩ := h
  exact ⟨c, ⟨fun i a b => Nat.lt_of_lt_of_le (col i a (by omega)) hu,
    fun i d a b t => fil i d a b (by omega)⟩,fun i hi => f i (hq i hi)⟩

def sin (p : Patron) (i : Nat) := p.filter (fun t => t.1 != i)

abbrev Cubiertos (n k : Nat) (p : Patron) (ejemplos : List (Nat × Nat)) :=
  ∀ t ∈ p, ∃ e ∈ ejemplos, t.1 = e.1 ∧ Test n k e.2 (sin p t.1)

theorem subpatron {n k : Nat} {p q : Patron} {ejemplos : List (Nat × Nat)}
    (h : Cubiertos n k p ejemplos) (sub : ∀ t ∈ q, t ∈ p)
    (falta : ∃ t ∈ p, ∀ u ∈ q, u.1 ≠ t.1) : Admite n k q := by
  obtain ⟨t,ht,ne⟩ := falta
  obtain ⟨e,_,_,cert⟩ := h t ht
  exact reducir (aplicar cert) (by omega) (by omega)
    (fun u hu => List.mem_filter.mpr ⟨sub u hu, by simp [ne u hu]⟩)

theorem minimo {p : Patron} {m n : Nat} (h : ¬Admite m 8 p) (s : Admite n 9 p)
    (r k : Nat) (hr : m ≤ r) (hr' : r ≤ n) : Admite r k p ↔ 9 ≤ k := by
  constructor
  · intro ok
    by_cases hk : 9 ≤ k
    · exact hk
    · exact False.elim (h (reducir ok hr (by omega) (fun _ t => t)))
  · intro hk
    exact reducir s hr' hk (fun _ t => t)

#print axioms aplicar
#print axioms subpatron
#print axioms minimo

end Erdos160.Prescripcion
