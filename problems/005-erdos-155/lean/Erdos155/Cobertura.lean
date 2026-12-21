module
public import Erdos155.Extremos
public import Erdos155.Busqueda

@[expose] public section
namespace Erdos155

private theorem incluye {x base n : Nat} {p : Nat → Bool} (h : todas base p n = true)
    (lo : base ≤ x) (hi : x < base+n) : p x = true := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [todas, Bool.and_eq_true] at h
    by_cases e : x = base+n
    · exact e.symm ▸ h.1
    · exact ih h.2 (by omega)

def Dist (p : Nat → Nat) (k t : Nat) := ∃ i j, i < j ∧ j ≤ k ∧ t = p j - p i

private theorem aparece {p : Nat → Nat} {k d rev : Nat} (h : p (k+1) ≤ d)
    (hr : ∀ i, rev.testBit i = true → ∃ j ≤ k, i = d - p j)
    (hp : ∀ j ≤ k, p j < p (k+1))
    (t : Nat) (ht : (rev >>> (d-p (k+1))).testBit t = true) :
    ∃ j ≤ k, t = p (k+1) - p j := by
  rw [Nat.testBit_shiftRight] at ht
  obtain ⟨j,hj,e⟩ := hr _ ht
  have := hp j hj
  exact ⟨j,hj,by omega⟩

private theorem recorre {r d : Nat} {p : Nat → Nat} (h : Regla (r+1) p)
    (hd : p r ≤ d) (otras : Nat → Prop)
    (libre : ∀ i j, i < j → j ≤ r → ¬ otras (p j - p i)) (f : Nat → Bool)
    {k u rev pasos : Nat} (e : k+pasos = r)
    (hu : ∀ t, u.testBit t = true → otras t ∨ Dist p k t)
    (hr : ∀ t, rev.testBit t = true → ∃ j ≤ k, t = d - p j)
    (ok : descarta d u rev (p k) f pasos = true) :
    ∃ z, f z = true ∧ ∀ t, z.testBit t = true → otras t ∨ Dist p r t := by
  induction pasos generalizing k u rev with
  | zero =>
    rw [Nat.add_zero] at e
    subst k
    exact ⟨u,ok,hu⟩
  | succ n ih =>
    have inc (j : Nat) (hj : j ≤ k) := h.crece j (k+1) (by omega) (by omega)
    have top (s : Nat) (hs : k+1+s ≤ r) : p (k+1) + s ≤ p (k+1+s) := by
      induction s with
      | zero => simp
      | succ s is =>
        have := is (by omega)
        have := h.crece (k+1+s) (k+1+(s+1)) (by omega) (by omega)
        omega
    have le := top n (by omega)
    rw [show k+1+n = r by omega] at le
    have nueva := aparece (p := p) (by omega : p (k+1) ≤ d) hr inc
    have vacia : (rev >>> (d - p (k+1))) &&& u = 0 := by
      apply Nat.eq_of_testBit_eq
      intro t
      rw [Nat.testBit_and, Nat.zero_testBit, Bool.eq_false_iff, ne_eq, Bool.and_eq_true]
      rintro ⟨ht,ht'⟩
      obtain ⟨j,hj,rfl⟩ := nueva t ht
      rcases hu _ ht' with ho|⟨a,b,ab,bk,eq⟩
      · exact libre _ _ (by omega) (by omega) ho
      · have := h.unica j (k+1) a b (by omega) (by omega) ab (by omega) eq
        omega
    have := inc k (Nat.le_refl _)
    rw [descarta] at ok
    have sigue := incluye (x := p (k+1)) ok (by omega) (by omega)
    simp only [vacia, beq_self_eq_true, ite_true] at sigue
    refine ih (k := k+1) (by omega) ?_ ?_ sigue
    · intro t ht
      rw [Nat.testBit_or, Bool.or_eq_true] at ht
      rcases ht with h₁|h₂
      · rcases hu _ h₁ with ho|⟨a,b,ab,bk,eq⟩
        · exact .inl ho
        · exact .inr ⟨a,b,ab,by omega,eq⟩
      · obtain ⟨j,hj,eq⟩ := nueva t h₂
        exact .inr ⟨j,k+1,by omega,by omega,eq⟩
    · intro t ht
      simp only [Nat.testBit_or, Bool.or_eq_true, Nat.one_shiftLeft, Nat.testBit_two_pow,
        decide_eq_true_eq] at ht
      rcases ht with h₁|h₂
      · obtain ⟨j,hj,eq⟩ := hr _ h₁
        exact ⟨j,by omega,eq⟩
      · exact ⟨k+1,by omega,h₂.symm⟩


private theorem arranque {p : Nat → Nat} (d : Nat) (h : p 0 = 0) :
    ∀ t, (inicio d (p 1)).testBit t = true → ∃ j ≤ 1, t = d - p j := by
  intro t ht
  simp only [inicio, Nat.one_shiftLeft, Nat.testBit_or, Bool.or_eq_true,
    Nat.testBit_two_pow, decide_eq_true_eq] at ht
  rcases ht with e|e
  · exact ⟨0,by decide,by omega⟩
  · exact ⟨1,by decide,e.symm⟩

theorem contra {r d : Nat} {a b : Nat → Nat} (h : Perfil r a b) (hr : 1 ≤ r)
    (ha : a 1 = 1) (hb : b 1 = 2) (hd : a r ≤ d) (he : b r ≤ d)
    (ok : excluye r d = true) : False := by
  have origen := h.origen
  have libre (i j : Nat) (ij : i < j) (jr : j ≤ r) : a j - a i ≠ 2 := by
    have := h.disj i j 0 1 ij jr (by decide) hr
    omega
  have seisBits (t : Nat) (ht : Nat.testBit 6 t = true) : t = 2 ∨ Dist a 1 t := by
    rw [show 6 = (2^1 ||| 2^2 : Nat) by decide, Nat.testBit_or, Bool.or_eq_true,
      Nat.testBit_two_pow, Nat.testBit_two_pow, decide_eq_true_eq, decide_eq_true_eq] at ht
    rcases ht with e|e
    · exact .inr ⟨0,1,by decide,by decide,by omega⟩
    · exact .inl e.symm
  unfold excluye at ok
  rw [← ha, show r - a 1 = r - 1 by omega] at ok
  obtain ⟨z,hz,hz'⟩ := recorre h.izq hd (fun t => t = 2) libre _
    (by omega : 1+(r-1) = r) seisBits (arranque d origen.1) ok
  have disj (i j : Nat) (ij : i < j) (jr : j ≤ r) : ¬ Dist a r (b j - b i) := by
    rintro ⟨k,l,kl,lr,e⟩
    exact h.disj k l i j kl lr ij jr e.symm
  have init (t : Nat) (ht : z.testBit t = true) : Dist a r t ∨ Dist b 1 t := by
    rcases hz' t ht with e|e
    · exact .inr ⟨0,1,by decide,by decide,by omega⟩
    · exact .inl e
  rw [← hb] at hz
  obtain ⟨_,bad,_⟩ := recorre h.der he (Dist a r) disj (fun _ => false)
    (by omega : 1+(r-1) = r) init (arranque d origen.2) hz
  exact Bool.noConfusion bad

end Erdos155
