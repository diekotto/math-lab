module
public import Erdos155.Umbrales

@[expose] public section
namespace Erdos155

structure Perfil (r : Nat) (a b : Nat → Nat) : Prop where
  izq : Regla (r+1) a
  der : Regla (r+1) b
  origen : a 0 = 0 ∧ b 0 = 0
  disj : ∀ i j k l, i < j → j ≤ r → k < l → l ≤ r → a j - a i ≠ b l - b k

theorem Perfil.inv {r : Nat} {a b : Nat → Nat} (h : Perfil r a b) : Perfil r b a :=
  ⟨h.der,h.izq,h.origen.symm,fun i j k l u v w z => Ne.symm (h.disj k l i j w z u v)⟩

private theorem recorta {m : Nat} {p : Nat → Nat} (h : Regla m p)
    {i j : Nat} (hij : i ≤ j) (hj : j < m) :
    J (j+1-i) ≤ p j - p i + 1 := by
  have monot (a b : Nat) (hab : a ≤ b) (hb : b < m) : p a ≤ p b := by
    rcases Nat.eq_or_lt_of_le hab with e|lt
    · exact e ▸ Nat.le_refl _
    · exact Nat.le_of_lt (h.crece a b lt hb)
  refine cabe.mp ⟨fun x => p (i+x) - p i, ⟨?_,?_⟩,?_⟩
  · intro x y xy hy
    have := monot i (i+x) (by omega) (by omega)
    have := h.crece (i+x) (i+y) (by omega) (by omega)
    omega
  · intro x y z w xy hy zw hw e
    have := monot i (i+x) (by omega) (by omega)
    have := monot i (i+y) (by omega) (by omega)
    have := monot i (i+z) (by omega) (by omega)
    have := monot i (i+w) (by omega) (by omega)
    have := h.unica (i+x) (i+y) (i+z) (i+w) (by omega) (by omega) (by omega)
      (by omega) (by omega)
    omega
  · intro x hx
    change p (i+x) - p i < p j - p i + 1
    have := monot (i+x) j (by omega) hj
    omega

def Limite (m r : Nat) (a : Nat → Nat) := ∀ i ≤ r, a i + J (m-i) ≤ J m

theorem extremos (m r : Nat) (hm : 2*r+1 ≤ m) :
    ∃ a b, Perfil r a b ∧ Limite m r a ∧ Limite m r b := by
  obtain ⟨p,h,hN⟩ := optimo m
  let a := fun i => p i - p 0
  let b := fun i => p (m-1) - p (m-1-i)
  have p0 (i : Nat) (hi : i ≤ r) : p 0 ≤ p i := by
    by_cases e : i = 0
    · subst i; omega
    · exact Nat.le_of_lt (h.crece _ _ (by omega) (by omega))
  have p1 (i : Nat) (hi : i ≤ r) : p (m-1-i) ≤ p (m-1) := by
    by_cases e : i = 0
    · subst i; simp
    · exact Nat.le_of_lt (h.crece _ _ (by omega) (by omega))
  have da (i j : Nat) (ij : i < j) (hj : j ≤ r) : a j - a i = p j - p i := by
    have := p0 i (by omega)
    have := p0 j hj
    unfold a
    omega
  have db (i j : Nat) (ij : i < j) (hj : j ≤ r) :
      b j - b i = p (m-1-i) - p (m-1-j) := by
    have := p1 i (by omega)
    have := p1 j hj
    unfold b
    omega
  have top := hN (m-1) (by omega)
  refine ⟨a,b,⟨⟨?_,?_⟩,⟨?_,?_⟩,by simp [a,b],?_⟩,?_,?_⟩
  · intro i j ij hj
    have := da i j ij (by omega)
    have := h.crece i j ij (by omega)
    omega
  · intro i j k l ij hj kl hl e
    rw [da i j ij (by omega), da k l kl (by omega)] at e
    exact h.unica _ _ _ _ ij (by omega) kl (by omega) e
  · intro i j ij hj
    have := db i j ij (by omega)
    have := h.crece (m-1-j) (m-1-i) (by omega) (by omega)
    omega
  · intro i j k l ij hj kl hl e
    rw [db i j ij (by omega), db k l kl (by omega)] at e
    have := h.unica (m-1-j) (m-1-i) (m-1-l) (m-1-k) (by omega) (by omega)
      (by omega) (by omega) e
    omega
  · intro i j k l ij hj kl hl e
    rw [da i j ij hj, db k l kl hl] at e
    have := h.unica i j (m-1-l) (m-1-k) ij (by omega) (by omega) (by omega) e
    omega
  · intro i hi
    have c := recorta h (i := i) (j := m-1) (by omega) (by omega)
    rw [show m-1+1-i = m-i by omega] at c
    have lo : p i ≤ p (m-1) := by
      rcases Nat.eq_or_lt_of_le (show i ≤ m-1 by omega) with eq|lt
      · rw [eq]; exact Nat.le_refl _
      · exact Nat.le_of_lt (h.crece _ _ lt (by omega))
    unfold a
    omega
  · intro i hi
    have c := recorta h (i := 0) (j := m-1-i) (by omega) (by omega)
    rw [show m-1-i+1-0 = m-i by omega] at c
    have := p1 i hi
    unfold b
    omega

theorem Perfil.huecos {r : Nat} {a b : Nat → Nat} (h : Perfil r a b) (hr : 1 ≤ r) :
    0 < a 1 ∧ 0 < b 1 ∧ a 1 ≠ b 1 := by
  have := h.izq.crece 0 1 (by decide) (by omega)
  have := h.der.crece 0 1 (by decide) (by omega)
  have := h.disj 0 1 0 1 (by decide) hr (by decide) hr
  have := h.origen
  omega

theorem dos (m : Nat) (hm : 3 ≤ m) : J (m-1) + 2 ≤ J m := by
  obtain ⟨a,b,h,l,r⟩ := extremos m 1 (by omega)
  have := h.huecos (by decide)
  have := l 1 (by decide)
  have := r 1 (by decide)
  omega

theorem orienta (m r : Nat) (hr : 1 ≤ r) (hm : 2*r+1 ≤ m) (salto : J m = J (m-1)+2) :
    ∃ a b, Perfil r a b ∧ Limite m r a ∧ Limite m r b ∧ a 1 = 1 ∧ b 1 = 2 := by
  obtain ⟨a,b,h,l,d⟩ := extremos m r hm
  have := h.huecos hr
  have := l 1 hr
  have := d 1 hr
  by_cases e : a 1 = 1
  · exact ⟨a,b,h,l,d,e,by omega⟩
  · exact ⟨b,a,h.inv,d,l,by omega,by omega⟩

theorem unoDos (k : Nat) (hk : k ≤ 2) : Vale k := by
  refine (criterio k).mpr ⟨2, fun m hm => ?_⟩
  have h := dos (m+1) (by omega)
  rw [Nat.add_sub_cancel] at h
  omega

theorem tres : Vale 3 ↔ ∃ M, ∀ m ≥ M, J m ≠ J (m-1)+2 := by
  rw [criterio]
  constructor
  · rintro ⟨M,h⟩
    refine ⟨M+1, fun m hm => ?_⟩
    have c := h (m-1) (by omega)
    rw [Nat.sub_add_cancel (by omega)] at c
    omega
  · rintro ⟨M,h⟩
    refine ⟨M+2, fun m hm => ?_⟩
    have c := h (m+1) (by omega)
    have d := dos (m+1) (by omega)
    rw [Nat.add_sub_cancel] at c d
    omega

end Erdos155
