module

public import Erdos160.Reflexion

@[expose] public section
namespace Erdos160.Ocupacion

def sitios : List Nat := List.range' 1 79

def sub (c : Nat → Nat) (z : Nat) (l : List Nat) := l.filter (fun i => c i == z)

def veces (c : Nat → Nat) (z : Nat) := (sub c z sitios).length

def Admisible (p : List Nat) : Prop :=
  p.Nodup ∧ (∀ i ∈ p, 1 ≤ i ∧ i ≤ 79) ∧
  ∀ a d, 1 ≤ a → 1 ≤ d → a+3*d ≤ 79 →
    ¬ (a ∈ p ∧ a+d ∈ p ∧ a+2*d ∈ p) ∧ ¬ (a ∈ p ∧ a+d ∈ p ∧ a+3*d ∈ p) ∧
    ¬ (a ∈ p ∧ a+2*d ∈ p ∧ a+3*d ∈ p) ∧ ¬ (a+d ∈ p ∧ a+2*d ∈ p ∧ a+3*d ∈ p)

def Posible (p q : List Nat) : Prop :=
  Admisible p ∧ Admisible q ∧ (∀ i ∈ p, i ∉ q) ∧
  ∀ a d, 1 ≤ a → 1 ≤ d → a+3*d ≤ 79 →
    ¬ ∀ i ∈ [a,a+d,a+2*d,a+3*d], i ∈ p ∨ i ∈ q

/-- Se permite reutilizar los dos colores en los demás puntos. -/
def Exclusion (m n : Nat) : Prop :=
  ∀ p q : List Nat, p.length = m → q.length = n → Posible p q →
  ∀ c, Colorea 79 7 c → ∀ x y, x ≠ y →
  (∀ i ∈ p, c i = x) → (∀ j ∈ q, c j = y) → False

def Calculos := Exclusion 17 0 ∧ Exclusion 16 14 ∧ Exclusion 15 15

variable {c : Nat → Nat} {x y m n : Nat}

private theorem indices {i : Nat} (h : i ∈ sitios) : 1 ≤ i ∧ i ≤ 79 := by
  obtain ⟨j,hj,e⟩ := List.mem_range'.mp h
  omega

private theorem color {p : List Nat} (h : p ⊆ sub c x sitios) (i : Nat) (hi : i ∈ p) :
    c i = x := eq_of_beq (List.mem_filter.mp (h hi)).2

private theorem valido {p : List Nat} (hc : Colorea 79 7 c) (h : p.Sublist (sub c x sitios)) :
    Admisible p := by
  have ht := h.trans List.filter_sublist
  refine ⟨ht.nodup (List.nodup_range' 1),fun _ hi => indices (ht.subset hi),?_⟩
  intro a d ha hd hn
  have mal := Nat.not_lt.mpr (hc.2 a d ha hd hn)
  have f := color h.subset
  refine ⟨?_,?_,?_,?_⟩ <;> rintro ⟨r,s,t⟩
  · exact mal (dos _ _ _ _ x (c (a+3*d))
      (Or.inl (f _ r)) (Or.inl (f _ s)) (Or.inl (f _ t)) (Or.inr rfl))
  · exact mal (dos _ _ _ _ x (c (a+2*d))
      (Or.inl (f _ r)) (Or.inl (f _ s)) (Or.inr rfl) (Or.inl (f _ t)))
  · exact mal (dos _ _ _ _ x (c (a+d))
      (Or.inl (f _ r)) (Or.inr rfl) (Or.inl (f _ s)) (Or.inl (f _ t)))
  · exact mal (dos _ _ _ _ x (c a)
      (Or.inr rfl) (Or.inl (f _ r)) (Or.inl (f _ s)) (Or.inl (f _ t)))

theorem aplicar (e : Exclusion m n) (hc : Colorea 79 7 c) (ne : x ≠ y)
    (hx : m ≤ veces c x) (hy : n ≤ veces c y) : False := by
  let p := (sub c x sitios).take m
  let q := (sub c y sitios).take n
  have hp : p.Sublist (sub c x sitios) := List.take_sublist _ _
  have hq : q.Sublist (sub c y sitios) := List.take_sublist _ _
  have f := color hp.subset
  have g := color hq.subset
  refine e p q (List.length_take_of_le hx) (List.length_take_of_le hy)
    ⟨valido hc hp,valido hc hq,fun i a b => ne ((f i a).symm.trans (g i b)),?_⟩ c hc x y ne f g
  intro a d ha hd hn cub
  have dosColores (i : Nat) (hi : i ∈ [a,a+d,a+2*d,a+3*d]) : c i = x ∨ c i = y :=
    (cub i hi).imp (f i) (g i)
  exact Nat.not_lt.mpr (hc.2 a d ha hd hn) (dos _ _ _ _ x y
    (dosColores a (by simp)) (dosColores (a+d) (by simp))
    (dosColores (a+2*d) (by simp)) (dosColores (a+3*d) (by simp)))

theorem superior (h : Calculos) (hc : Colorea 79 7 c) (ne : x ≠ y) :
    veces c x + veces c y ≤ 29 := by
  have hx : veces c x ≤ 16 :=
    Nat.le_of_not_gt fun t => aplicar h.1 hc ne t (Nat.zero_le _)
  have hy : veces c y ≤ 16 :=
    Nat.le_of_not_gt fun t => aplicar h.1 hc ne.symm t (Nat.zero_le _)
  apply Nat.le_of_not_gt
  intro t
  by_cases gx : 16 ≤ veces c x
  · exact aplicar h.2.1 hc ne gx (by omega)
  by_cases gy : 16 ≤ veces c y
  · exact aplicar h.2.1 hc ne.symm gy (by omega)
  exact aplicar h.2.2 hc ne (by omega) (by omega)

private theorem total (hc : Colorea 79 7 c) : ((List.range 7).map (veces c)).sum = 79 := by
  suffices ∀ l : List Nat, l ⊆ sitios →
      ((List.range 7).map (fun i => (sub c i l).length)).sum = l.length by
    have get := this sitios (fun _ h => h)
    rw [show sitios.length = 79 by simp [sitios]] at get
    exact get
  intro l
  induction l with
  | nil => simp [sub,show List.range 7 = [0,1,2,3,4,5,6] by decide]
  | cons i l ih =>
    intro h
    obtain ⟨hi,hl⟩ := List.cons_subset.mp h
    have ind := ih hl
    have := hc.1 i (indices hi).1 (indices hi).2
    have v : c i = 0 ∨ c i = 1 ∨ c i = 2 ∨ c i = 3 ∨ c i = 4 ∨ c i = 5 ∨ c i = 6 := by omega
    rw [show List.range 7 = [0,1,2,3,4,5,6] by decide] at ind ⊢
    rcases v with v|v|v|v|v|v|v <;> simp [sub,v] at ind ⊢ <;> omega

private theorem sumar {l r : List Nat} (h : l.Perm r) : l.sum = r.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap x y l => simp only [List.sum_cons]; omega
  | trans _ _ a b => exact a.trans b

/-- De cinco cantidades con cada suma de dos a lo sumo 29 se deduce un total de 71 o menos. -/
private theorem cinco (l : List Nat) (hl : l.length = 5)
    (h : l.Pairwise (fun i j => i+j ≤ 29)) : l.sum ≤ 71 := by
  match l with
  | [a,b,d,e,f] =>
    simp [List.pairwise_cons] at h
    simp only [List.sum_cons,List.sum_nil]
    omega
  | [] | [_] | [_,_] | [_,_,_] | [_,_,_,_] | _::_::_::_::_::_::_ => simp at hl

theorem limites (h : Calculos) (hc : Colorea 79 7 c) (hx : x < 7) (hy : y < 7) (ne : x ≠ y) :
    8 ≤ veces c x + veces c y ∧ veces c x + veces c y ≤ 29 := by
  let r := ((List.range 7).erase x).erase y
  have p : (List.range 7).Perm (x::y::r) :=
    (List.perm_cons_erase (List.mem_range.mpr hx)).trans
      ((List.perm_cons_erase ((List.mem_erase_of_ne ne.symm).mpr (List.mem_range.mpr hy))).cons x)
  have size := p.length_eq
  simp at size
  have nd := p.nodup List.nodup_range
  have nr : r.Nodup := (List.nodup_cons.mp (List.nodup_cons.mp nd).2).2
  have max : (r.map (veces c)).sum ≤ 71 := by
    apply cinco _ (by rw [List.length_map]; omega)
    rw [List.pairwise_map]
    exact (List.nodup_iff_pairwise_ne.mp nr).imp fun ne' => superior h hc ne'
  have cuenta := sumar (p.map (veces c))
  rw [total hc] at cuenta
  simp only [List.map_cons,List.sum_cons] at cuenta
  exact ⟨by omega,superior h hc ne⟩

#print axioms aplicar
#print axioms superior
#print axioms limites

end Erdos160.Ocupacion
