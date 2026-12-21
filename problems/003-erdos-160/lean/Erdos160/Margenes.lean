module

public import Erdos160.Escalas

@[expose] public section
namespace Erdos160.Prescripciones
open Escalas
set_option autoImplicit false

/-- El intervalo tiene l lugares antes de la progresión y r después. -/
def largo (m d l r : Nat) := l+1+(m-1)*d+r

def Extiende (p : Nat → Nat) (m d l r k : Nat) : Prop :=
  ∃ c, Colorea (largo m d l r) k c ∧ ∀ j, j < m → c (l+1+j*d) = p j

/-- u y v son los márgenes medidos en pasos enteros. -/
def Bordes (p : Nat → Nat) (m u v : Nat) : Prop :=
  ∀ i h, 0 < h → i+2*h < m → p i = p (i+h) → p i = p (i+2*h) →
    u+i < h ∧ m+v ≤ i+3*h

structure Datos (p : Nat → Nat) (m d l r : Nat) : Prop where
  largoPos : 0 < m
  paso : 0 < d
  cabe : largo m d l r ≤ 79
  cuatro : Colores p m
  interior : Interior p m
  bordes : Bordes p m (l/d) (r/d)

variable {m d l r : Nat} {p : Nat → Nat}

private theorem iguales (x y : Nat) :
    [x,y,y,y].eraseDups.length < 3 ∧ [y,y,y,x].eraseDups.length < 3 := by
  by_cases e : x = y
  · subst x; simp [List.eraseDups_cons]
  · simp [List.eraseDups_cons, beq_eq_false_iff_ne.mpr e, beq_eq_false_iff_ne.mpr (Ne.symm e)]

theorem necesaria {k : Nat} (hd : 0 < d) (he : Extiende p m d l r k) :
    Interior p m ∧ Bordes p m (l/d) (r/d) := by
  obtain ⟨c,hc,eq⟩ := he
  let a := l+1
  have act (i h : Nat) : a+(i+h)*d = a+i*d+h*d := by rw [Nat.add_mul, ← Nat.add_assoc]
  have dos (i h : Nat) : a+(i+2*h)*d = a+i*d+2*(h*d) := by rw [act, Nat.mul_assoc]
  have tres (i h : Nat) : a+(i+3*h)*d = a+i*d+3*(h*d) := by rw [act, Nat.mul_assoc]
  have limite (i : Nat) (hi : i < m) : a+i*d ≤ largo m d l r := by
    have := Nat.mul_le_mul_right d (by omega : i ≤ m-1)
    unfold largo a; omega
  change ∀ j, j < m → c (a+j*d) = p j at eq
  have ha : 1 ≤ a := by unfold a; omega
  constructor
  · intro i h hh hj
    have s := hc.2 (a+i*d) (h*d) (by omega) (Nat.mul_pos hh hd) (by rw [← tres]; exact limite _ hj)
    rw [← act, ← dos, ← tres,eq i (by omega),eq _ (by omega),eq _ (by omega),eq _ (by omega)] at s
    exact s
  · intro i h hh hj e1 e2
    have iz := limite _ hj
    rw [dos] at iz
    have un := eq (i+h) (by omega)
    have dos' := eq (i+2*h) hj
    rw [act, ← e1] at un
    rw [dos, ← e2] at dos'
    constructor
    · rw [← Nat.add_mul_div_right l i hd, Nat.div_lt_iff_lt_mul hd]
      apply Nat.lt_of_not_ge
      intro ht
      have ha' : 1 ≤ a+i*d-h*d := by unfold a; omega
      have z := hc.2 (a+i*d-h*d) (h*d) ha' (Nat.mul_pos hh hd) (by omega)
      rw [show a+i*d-h*d+h*d=a+i*d by omega,
          show a+i*d-h*d+2*(h*d)=a+i*d+h*d by omega,
          show a+i*d-h*d+3*(h*d)=a+i*d+2*(h*d) by omega, eq i (by omega),un,dos'] at z
      exact Nat.not_lt_of_le z (iguales _ _).1
    · have hlt : largo m d l r < a+(i+3*h)*d := by
        rw [tres]
        apply Nat.lt_of_not_ge
        intro ht
        have z := hc.2 (a+i*d) (h*d) (by omega) (Nat.mul_pos hh hd) ht
        rw [eq i (by omega), un, dos'] at z
        exact Nat.not_lt_of_le z (iguales _ _).2
      have hr : r+(m-1)*d < (i+3*h)*d := by unfold largo a at hlt; omega
      have hq := (Nat.div_lt_iff_lt_mul hd).mpr hr
      rw [Nat.add_mul_div_right _ _ hd] at hq
      omega

def espejo (p : Nat → Nat) (m j : Nat) := p (m-1-j)

private theorem invertir {a b c d : Nat} (ha : a<8) (hb : b<8) (hc : c<8) (hd : d<8)
    (h : 3 ≤ [a,b,c,d].eraseDups.length) : 3 ≤ [d,c,b,a].eraseDups.length := by
  have v : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, ∀ c ∈ List.range 8, ∀ d ∈ List.range 8,
      3 ≤ [a,b,c,d].eraseDups.length → 3 ≤ [d,c,b,a].eraseDups.length := by decide +kernel
  exact v _ (List.mem_range.mpr ha) _ (List.mem_range.mpr hb)
    _ (List.mem_range.mpr hc) _ (List.mem_range.mpr hd) h

theorem Datos.invertir (s : Datos p m d l r) : Datos (espejo p m) m d r l := by
  refine ⟨s.largoPos,s.paso,by unfold largo; have := s.cabe; unfold largo at this; omega,
          fun j hj => s.cuatro _ (by omega), ?_, ?_⟩
  · intro i h hh hj
    let a := m-1-(i+3*h)
    have ha : a+(i+3*h)+1=m := by unfold a; omega
    have lim (j : Nat) (hj : j<m) : p j < 8 := Nat.lt_trans (s.cuatro j hj) (by decide)
    have t := Prescripciones.invertir (lim a (by omega)) (lim (a+h) (by omega))
      (lim (a+2*h) (by omega)) (lim (a+3*h) (by omega)) (s.interior a h hh (by omega))
    unfold espejo
    rwa [show m-1-i=a+3*h by omega, show m-1-(i+h)=a+2*h by omega, show m-1-(i+2*h)=a+h by omega]
  · intro i h hh hj e1 e2
    let a := m-1-(i+2*h)
    have ha : a+(i+2*h)+1=m := by unfold a; omega
    unfold espejo at e1 e2
    rw [show m-1-i=a+2*h by omega, show m-1-(i+h)=a+h by omega] at e1
    rw [show m-1-i=a+2*h by omega] at e2
    have := s.bordes a h hh (by omega) (e2.symm.trans e1) e2.symm
    omega

theorem reflejar {k : Nat} (hk : k ≤ 8) (he : Extiende (espejo p m) m d r l k) : Extiende p m d l r k := by
  obtain ⟨c,hc,eq⟩ := he
  let n := largo m d l r
  have en : largo m d r l = n := by unfold n largo; omega
  rw [en] at hc
  change ∃ v, Colorea n k v ∧ _
  have lim (i : Nat) (h : 1 ≤ i) (j : i ≤ n) : c i < 8 := Nat.lt_of_lt_of_le (hc.1 i h j) hk
  refine ⟨fun i => c (n+1-i),⟨fun i hi hj => hc.1 _ (by omega) (by omega),?_⟩,?_⟩
  · intro i h hi hh hj
    let a := n+1-(i+3*h)
    have ha : a+i+3*h=n+1 := by unfold a; omega
    have t := invertir (lim a (by omega) (by omega)) (lim (a+h) (by omega) (by omega))
      (lim (a+2*h) (by omega) (by omega)) (lim (a+3*h) (by omega) (by omega))
      (hc.2 a h (by omega) hh (by omega))
    dsimp only
    rwa [show n+1-i=a+3*h by omega, show n+1-(i+h)=a+2*h by omega, show n+1-(i+2*h)=a+h by omega]
  · intro j hj
    have he := eq (m-1-j) (by omega)
    unfold espejo at he
    rw [show m-1-(m-1-j)=j by omega] at he
    have hd := Nat.mul_le_mul_right d (by omega : j ≤ m-1)
    rw [Nat.sub_mul] at he
    dsimp only
    rwa [show n+1-(l+1+j*d) = r+1+((m-1)*d-j*d) by unfold n largo; omega]

theorem ordenar {k : Nat} (hk : 4 ≤ k) (s : Datos p m d l r)
    (h : ∀ q, Datos q m d l r → Ordenado q m → Extiende q m d l r k) :
    Extiende p m d l r k := by
  obtain ⟨f,g,hg,hf,cu,och,ord⟩ := normalizar p s.cuatro m (Nat.le_refl _)
  have hc' : Interior (f ∘ p) m := by
    intro i t ht hb
    have v := Seis.renombrar f hg.injective [p i, p (i+t), p (i+2*t), p (i+3*t)]
    exact Nat.le_trans (s.interior i t ht hb) (Nat.le_of_eq v.symm)
  have ht' : Bordes (f ∘ p) m (l/d) (r/d) :=
    fun i t ht hb h1 h2 => s.bordes i t ht hb (hg.injective h1) (hg.injective h2)
  obtain ⟨c,hv,eq⟩ := h _ ⟨s.largoPos,s.paso,s.cabe,cu,hc',ht'⟩ ord
  refine ⟨g ∘ c, ⟨fun i hi hj => och k hk _ (hv.1 i hi hj), ?_⟩, ?_⟩
  · intro i t hi ht hb
    have v := Seis.renombrar g hf.injective [c i,c (i+t),c (i+2*t),c (i+3*t)]
    exact Nat.le_trans (hv.2 i t hi ht hb) (Nat.le_of_eq v.symm)
  · intro i hi
    change g (c (l+1+i*d)) = p i
    rw [eq i hi]; exact hg (p i)

end Erdos160.Prescripciones
