module
public import Erdos155.Pequenos

@[expose] public section
namespace Erdos155

theorem triangular (l : List Nat) (hl : l.Nodup) (pos : ∀ x ∈ l, 0 < x) :
    l.length * (l.length+1) ≤ 2*l.sum := by
  induction n : l.length using Nat.strongRecOn generalizing l with
  | ind n ih =>
    cases h : l.max? with
    | none =>
      have := List.max?_eq_none_iff.mp h
      subst l; rw [← n]; simp
    | some a =>
      obtain ⟨ha,top⟩ := List.max?_eq_some_iff.mp h
      have sub : l ⊆ List.range' 1 a := by
        intro x hx
        have := pos x hx
        have := top x hx
        simp
        omega
      have c := hl.length_le_of_subset sub
      rw [List.length_range'] at c
      have pe := List.perm_cons_erase ha
      have len := pe.length_eq
      rw [List.length_cons] at len
      have k := ih (l.erase a).length (by omega) _ (hl.sublist List.erase_sublist)
        (fun x hx => pos x (List.erase_sublist.subset hx)) rfl
      rw [pe.sum_nat,List.sum_cons,← n,len]
      simp only [Nat.succ_mul, Nat.mul_succ] at k ⊢
      omega

private theorem suma_le {α : Type} (l : List α) (f g : α → Nat) (h : ∀ x ∈ l, f x ≤ g x) :
    (l.map f).sum ≤ (l.map g).sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.map_cons,List.sum_cons]
    exact Nat.add_le_add (h a (by simp)) (ih fun x hx => h x (by simp [hx]))

private theorem suma_mul {α : Type} (l : List α) (w : Nat) (f : α → Nat) :
    (l.map fun x => w * f x).sum = w * (l.map f).sum := by
  induction l with
  | nil => simp
  | cons _ l ih => simp only [List.map_cons,List.sum_cons,ih,Nat.mul_add]

private theorem por_cortes {α : Type} (l : List α) (c : α → Nat) (g : Nat → Nat)
    (k : α → Nat → Nat) (r : Nat)
    (h : ∀ x ∈ l, c x ≤ ((List.range r).map fun i => k x i * g i).sum) :
    (l.map c).sum ≤ ((List.range r).map fun i => (l.map fun x => k x i).sum * g i).sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have u := h a (by simp)
    have v := ih (fun x hx => h x (by simp [hx]))
    rw [List.map_cons,List.sum_cons]
    refine Nat.le_trans (Nat.add_le_add u v) (Nat.le_of_eq ?_)
    generalize List.range r = is
    clear h u v
    induction is with
    | nil => simp
    | cons i is hi =>
      simp only [List.map_cons,List.sum_cons,Nat.add_mul] at hi ⊢
      omega

abbrev Fila := Nat × Nat

def grupo (m : Nat) (w : Fila) :=
  (pares m).filter fun ij => decide (ij.2 ≤ ij.1 + ((w.2 >>> (4*(m-1-ij.1))) &&& 15))

def paso (ij : Nat × Nat) (k : Nat) : Nat :=
  if ij.1 ≤ k ∧ k < ij.2 then 1 else 0

def carga (m : Nat) (w : Fila) (k : Nat) :=
  w.1 * ((grupo m w).map fun ij => paso ij k).sum

def minimoFila (m : Nat) (w : Fila) :=
  let n := (grupo m w).length
  w.1 * (n * (n+1))

private theorem telescopio {m : Nat} {p : Nat → Nat} (h : Regla m p)
    (x : Nat × Nat) (hx : x.1 < x.2) (_hm : x.2 < m) (r : Nat) (hr : r < m) :
    ((List.range r).map fun i => paso x i * (p (i+1) - p i)).sum =
      p (min r x.2) - p (min r x.1) := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [List.range_succ,List.map_append,List.sum_append,ih (by omega)]
    simp only [List.map_singleton,List.sum_singleton,paso]
    by_cases small : r < x.1
    · simp [Nat.min_eq_left (show r ≤ x.2 by omega), Nat.min_eq_left (show r ≤ x.1 by omega),
        Nat.min_eq_left (show r+1 ≤ x.2 by omega), Nat.min_eq_left (show r+1 ≤ x.1 by omega),
        show ¬ x.1 ≤ r by omega]
    by_cases big : x.2 ≤ r
    · simp [Nat.min_eq_right (show x.1 ≤ r by omega), Nat.min_eq_right big,
        Nat.min_eq_right (show x.2 ≤ r+1 by omega), Nat.min_eq_right (show x.1 ≤ r+1 by omega),
        show ¬ r < x.2 by omega]
    have := h.crece r (r+1) (by omega) hr
    have le : p x.1 ≤ p r := by
      rcases Nat.eq_or_lt_of_le (show x.1 ≤ r by omega) with e|lt
      · exact e ▸ Nat.le_refl _
      · exact Nat.le_of_lt (h.crece _ _ lt (by omega))
    simp only [Nat.min_eq_left (show r ≤ x.2 by omega), Nat.min_eq_right (show x.1 ≤ r by omega),
      Nat.min_eq_left (show r+1 ≤ x.2 by omega), Nat.min_eq_right (show x.1 ≤ r+1 by omega),
      ite_eq_left (show x.1 ≤ r ∧ r < x.2 by omega), Nat.one_mul]
    omega

private theorem fila {m : Nat} {p : Nat → Nat} (h : Regla m p) (hm : 1 < m) (w : Fila) :
    minimoFila m w ≤ ((List.range (m-1)).map fun i =>
      carga m w i * (2*(p (i+1) - p i))).sum := by
  let d := fun x : Nat × Nat => p x.2 - p x.1
  let g := fun i => 2 * (p (i+1) - p i)
  have indices {x : Nat × Nat} (hx : x ∈ grupo m w) : x.1 < x.2 ∧ x.2 < m := by
    exact indicesPar (List.mem_filter.mp hx).1
  have distintas : ((grupo m w).map d).Nodup := by
    apply List.pairwise_map.mpr
    refine List.Pairwise.imp_of_mem ?_ ((sinRepetir m).sublist List.filter_sublist)
    intro x y hx hy ne eq
    obtain ⟨ij,jm⟩ := indices hx
    obtain ⟨kl,lm⟩ := indices hy
    obtain ⟨e,f⟩ := h.unica _ _ _ _ ij jm kl lm eq
    exact ne (Prod.ext e f)
  have c := triangular _ distintas (by
    intro t ht
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp ht
    obtain ⟨ij,jm⟩ := indices hx
    have := h.crece _ _ ij jm
    unfold d
    omega)
  rw [List.length_map] at c
  have z := por_cortes (grupo m w) (fun x => 2*d x) g paso (m-1) (by
    intro x hx
    obtain ⟨ij,jm⟩ := indices hx
    have e := telescopio h x ij jm (m-1) (by omega)
    rw [Nat.min_eq_right (by omega : x.2 ≤ m-1),Nat.min_eq_right (by omega : x.1 ≤ m-1)] at e
    unfold d g
    simp only [Nat.mul_left_comm (paso x _) 2, suma_mul, e]
    exact Nat.le_refl _)
  rw [suma_mul] at z
  have total := Nat.mul_le_mul_left w.1 (Nat.le_trans c z)
  unfold minimoFila carga
  simp only [Nat.mul_assoc, suma_mul]
  exact total

theorem cotaDual (m D L : Nat) (filas : List Fila) (hm : 1 < m)
    (peso : ∀ i ∈ List.range (m-1), (filas.map fun w => carga m w i).sum ≤ D)
    (valor : 2*D*L < (filas.map (minimoFila m)).sum) : L+2 ≤ J m := by
  obtain ⟨p,h,hc⟩ := optimo m
  let g := fun i => 2 * (p (i+1) - p i)
  have total := por_cortes filas (minimoFila m) g (carga m) (m-1) (fun w _ => fila h hm w)
  have c := suma_le (List.range (m-1)) (fun i => (filas.map fun w => carga m w i).sum * g i)
    (fun i => D * g i) (fun i hi => Nat.mul_le_mul_right _ (peso i hi))
  rw [suma_mul] at c
  have pasos := telescopio h (0,m-1) (by simp; omega) (by simp; omega) (m-1) (by omega)
  simp only [paso,Nat.zero_le,true_and,Nat.min_self,Nat.min_zero] at pasos
  have eq : ((List.range (m-1)).map g).sum = 2 * (p (m-1) - p 0) := by
    unfold g
    rw [suma_mul, ← pasos]
    congr 2
    apply List.map_congr_left
    intro i hi
    simp [List.mem_range.mp hi]
  rw [eq,← Nat.mul_assoc,Nat.mul_comm D 2] at c
  have big := Nat.lt_of_lt_of_le valor (Nat.le_trans total c)
  have endlt := hc (m-1) (by omega)
  have : L < p (m-1)-p 0 :=
    Nat.lt_of_not_ge fun le => Nat.not_le_of_lt big (Nat.mul_le_mul_left _ le)
  omega

end Erdos155
