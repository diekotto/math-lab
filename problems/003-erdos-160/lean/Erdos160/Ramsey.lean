module

@[expose] public section
namespace Erdos160.Ramsey

private theorem separar {α : Type} (p : α → Bool) (l : List α) :
    (l.filter p).length + (l.filter fun x => !(p x)).length = l.length := by
  induction l with
  | nil => rfl
  | cons a t ih => cases h : p a <;> simp [h] <;> omega

private theorem casillas {α : Type} {q n : Nat} {s : List α} (c : α → Nat)
    (col : ∀ x ∈ s, c x < q) (larga : q*n < s.length) :
    ∃ (l : List α) (u : Nat), l.Sublist s ∧ n < l.length ∧ u < q ∧ ∀ x ∈ l, c x = u := by
  induction q generalizing s with
  | zero =>
    cases s with
    | nil => simp at larga
    | cons a t => exact absurd (col a (by simp)) (Nat.not_lt_zero _)
  | succ q ih =>
    let p x := decide (c x = q)
    by_cases h : n < (s.filter p).length
    · refine ⟨_,q,List.filter_sublist,h,Nat.lt_succ_self _,fun x hx => ?_⟩
      exact of_decide_eq_true (List.mem_filter.mp hx).2
    have d := separar p s
    rw [Nat.succ_mul] at larga
    have t : ∀ x ∈ s.filter (fun x => !(p x)), c x < q := by
      intro x hx
      simp only [p,List.mem_filter,Bool.not_eq_true',decide_eq_false_iff_not] at hx
      have := col x hx.1
      omega
    obtain ⟨l,u,g,y,j,b⟩ := ih t (by omega)
    exact ⟨l,u,g.trans List.filter_sublist,y,by omega,b⟩

private def Seleccion (q m : Nat) : Prop :=
  ∀ r : Nat, ∃ N : Nat, ∀ (s : List Nat), N ≤ s.length →
    ∀ c : List Nat → Nat, (∀ l, c l < q) →
    ∃ (t : List Nat) (u : Nat), t.Sublist s ∧ r ≤ t.length ∧ u < q ∧
      ∀ l, l.Sublist t → l.length = m → c l = u

-- Primero conseguir que el color de una selección dependa solo del primer elemento.
private theorem primero {q m : Nat} (rec : Seleccion q m) (r : Nat) :
    ∃ N : Nat, ∀ (s : List Nat), N ≤ s.length →
      ∀ c : List Nat → Nat, (∀ l, c l < q) →
      ∃ t : List (Nat × Nat), (t.map Prod.fst).Sublist s ∧ r ≤ t.length ∧
        (∀ p ∈ t, p.2 < q) ∧ ∀ p l, (p::l).Sublist t → l.length = m →
          c (p.1::l.map Prod.fst) = p.2 := by
  induction r with
  | zero => exact ⟨0,fun _ _ _ _ => ⟨[],by simp⟩⟩
  | succ r ih =>
    obtain ⟨M,ih⟩ := ih
    obtain ⟨N,hN⟩ := rec M
    refine ⟨N+1,?_⟩
    rintro (_|⟨a,s⟩) hs c h
    · simp at hs
    have : N ≤ s.length := by simpa using hs
    obtain ⟨v,u,g,l,hu,hv⟩ := hN s this (fun t => c (a::t)) fun _ => h _
    obtain ⟨t,f,k,hq,ht⟩ := ih v l c h
    refine ⟨(a,u)::t, (f.trans g).cons_cons a,by simpa using k,?_,?_⟩
    · exact List.forall_mem_cons.mpr ⟨hu,hq⟩
    intro p b sub w
    rcases List.sublist_cons_iff.mp sub with j|⟨b',j,j'⟩
    · exact ht p b j w
    · cases j
      exact hv _ ((j'.map Prod.fst).trans f) (by simpa using w)

private theorem uniforme (q m : Nat) : Seleccion q m := by
  induction m with
  | zero =>
    intro r
    refine ⟨r,fun s hs c h => ⟨s,c [],.refl _,hs,h _,?_⟩⟩
    intro l _ hl
    simp at hl
    rw [hl]
  | succ m ih =>
    intro r
    obtain ⟨N,hN⟩ := primero ih (q*r+1)
    refine ⟨N,?_⟩
    intro s hs c h
    obtain ⟨t,a,b,d,e⟩ := hN s hs c h
    obtain ⟨v,u,g,l,hu,hv⟩ := casillas Prod.snd d (n:=r) b
    refine ⟨_,u,(g.map Prod.fst).trans a,by simp; omega,hu,?_⟩
    intro x hx lx
    obtain ⟨_|⟨p,L⟩,j,rfl⟩ := List.sublist_map_iff.mp hx
    · simp at lx
    · exact (e p L (j.trans g) (by simpa using lx)).trans (hv p (j.mem (by simp)))

/-- Varios tamaños y coloraciones, restringidos a una misma lista. -/
theorem simultanea {α : Type} (q : Nat) (m : α → Nat) (pruebas : List α) (r : Nat) :
    ∃ N : Nat, ∀ s : List Nat, N ≤ s.length →
      ∀ c : α → List Nat → Nat, (∀ p l, c p l < q) →
      ∃ t : List Nat, t.Sublist s ∧ r ≤ t.length ∧
        ∀ p ∈ pruebas, ∀ u v : List Nat, u.Sublist t → v.Sublist t →
          u.length = m p → v.length = m p → c p u = c p v := by
  induction pruebas with
  | nil => exact ⟨r,fun s hs _ _ => ⟨s,.refl _,hs,by simp⟩⟩
  | cons p l ih =>
    obtain ⟨M,ih⟩ := ih
    obtain ⟨N,hN⟩ := uniforme q (m p) M
    refine ⟨N,?_⟩
    intro s hs c h
    obtain ⟨v,u,g,d,_,hv⟩ := hN s hs (c p) (h p)
    obtain ⟨t,f,k,ht⟩ := ih v d c h
    refine ⟨_,f.trans g,k,?_⟩
    intro a ha x y hx hy lx ly
    rcases List.mem_cons.mp ha with rfl|a
    · exact (hv _ (hx.trans f) lx).trans (hv _ (hy.trans f) ly).symm
    · exact ht _ a x y hx hy lx ly

def cuadrado (B : Nat) : List (Nat × Nat) :=
  (List.range (B+1)).flatMap fun i => (List.range (B+1)).map fun j => (i,j)

theorem casilla {i j B : Nat} (a : i ≤ B) (b : j ≤ B) : (i,j) ∈ cuadrado B :=
  List.mem_flatMap.mpr ⟨i,List.mem_range.mpr (by omega),List.mem_map.mpr ⟨j,List.mem_range.mpr (by omega),rfl⟩⟩

private theorem copias (B q : Nat) :
    ∃ L : Nat, ∀ c : Nat → Nat → Nat, (∀ i j, c i j < q) →
      ∃ a b : Nat, a < b ∧ b ≤ L ∧ ∀ i j, i ≤ B → j ≤ B →
        c (a+i) (L-a+j) = c (b+i) (L-b+j) := by
  obtain ⟨L,hL⟩ := simultanea q (fun _ => 1) (cuadrado B) 2
  refine ⟨L,?_⟩
  intro c col
  let f (p : Nat × Nat) (l : List Nat) := c (l.headD 0 + p.1) (L-l.headD 0+p.2)
  obtain ⟨_|⟨a,_|⟨b,t⟩⟩,s,len,h⟩ := hL (List.range (L+1)) (by simp) f (fun _ _ => col _ _)
  · simp at len
  · simp at len
  have ord := List.Pairwise.sublist s (List.pairwise_lt_range (n:=L+1))
  have ab := (List.pairwise_cons.mp ord).1 b (by simp)
  have bl := List.mem_range.mp (s.mem (show b ∈ a::b::t by simp))
  refine ⟨a,b,ab,by omega,?_⟩
  intro i j hi hj
  exact h _ (casilla hi hj) [a] [b] (by simp) (by simp) rfl rfl

/-- Las tres esquinas de una copia homotética del triángulo rectángulo. -/
def Esquina (c : Nat → Nat → Nat) (B : Nat) : Prop :=
  ∃ x y d : Nat, 0 < d ∧ x+d ≤ B ∧ y+d ≤ B ∧
    c x y = c (x+d) y ∧ c x y = c x (y+d)

private theorem enfocar (q r : Nat) :
    ∃ B : Nat, ∀ c : Nat → Nat → Nat, (∀ i j, c i j < q) → ¬Esquina c B →
      ∃ (x y : Nat) (l : List Nat), x ≤ B ∧ y ≤ B ∧ l.Nodup ∧ r ≤ l.length ∧
        ∀ u ∈ l, ∃ d : Nat, 0 < d ∧ x+d ≤ B ∧ y+d ≤ B ∧
          c (x+d) y = u ∧ c x (y+d) = u := by
  induction r with
  | zero => exact ⟨0,fun _ _ _ => ⟨0,0,[],by simp⟩⟩
  | succ r ih =>
    obtain ⟨B,hB⟩ := ih
    obtain ⟨L,hL⟩ := copias B q
    refine ⟨L+B,?_⟩
    intro c col no
    obtain ⟨a,b,ab,bl,eq⟩ := hL c col
    let f i j := c (a+i) (L-a+j)
    have nf : ¬Esquina f B := by
      rintro ⟨i,j,d,t,u,v,e,g⟩
      exact no ⟨a+i,L-a+j,d,t,by omega,by omega,
        by simpa [f,Nat.add_assoc] using e,by simpa [f,Nat.add_assoc] using g⟩
    obtain ⟨x,y,l,hx,hy,nd,len,h⟩ := hB f (fun _ _ => col _ _) nf
    have nuevo : f x y ∉ l := by
      intro m
      obtain ⟨d,t,u,v,e,g⟩ := h _ m
      exact nf ⟨x,y,d,t,u,v,e.symm,g.symm⟩
    refine ⟨a+x,L-b+y,f x y::l,by omega,by omega,List.nodup_cons.mpr ⟨nuevo,nd⟩,
      by simpa using len,?_⟩
    intro u m
    rcases List.mem_cons.mp m with rfl | m
    · refine ⟨b-a,by omega,by omega,by omega,?_,?_⟩
      · rw [show a+x+(b-a) = b+x by omega]
        exact (eq x y hx hy).symm
      · rw [show L-b+y+(b-a) = L-a+y by omega]
    · obtain ⟨d,t,h1,h2,e,g⟩ := h _ m
      refine ⟨b-a+d,by omega,by omega,by omega,?_,?_⟩
      · rw [show a+x+(b-a+d) = b+(x+d) by omega,← eq (x+d) y h1 hy]
        exact e
      · rw [show L-b+y+(b-a+d) = L-a+(y+d) by omega]
        exact g

theorem esquina (q : Nat) :
    ∃ B : Nat, ∀ c : Nat → Nat → Nat, (∀ i j, c i j < q) → Esquina c B := by
  obtain ⟨B,h⟩ := enfocar q (q+1)
  refine ⟨B,fun c col => Classical.byContradiction fun no => ?_⟩
  obtain ⟨x,y,l,_,_,nd,len,f⟩ := h c col no
  have sub : l ⊆ List.range q := by
    intro u hu
    obtain ⟨d,_,_,_,e,_⟩ := f _ hu
    exact List.mem_range.mpr (e ▸ col (x+d) y)
  have := nd.length_le_of_subset sub
  simp at this
  omega

#print axioms simultanea
#print axioms esquina

end Erdos160.Ramsey
