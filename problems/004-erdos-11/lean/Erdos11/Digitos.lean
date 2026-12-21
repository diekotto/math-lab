module

public import Std

@[expose] public section
namespace Erdos11

private def libres (q : Nat) (s : List Nat) (g : Nat → Nat) :=
  (List.range q).filter fun d => d ∉ s.map g

-- Si falta un dígito, separamos una etiqueta de un grupo repetido.
private theorem repartir (q : Nat) (s : List Nat) (f : Nat → Nat) (cota : ∀ i, f i < q) :
    ∃ g : Nat → Nat, (∀ i, g i < q) ∧
      (∀ i ∈ s, ∀ j ∈ s, g i = g j → f i = f j) ∧
      ((∀ i ∈ s, ∀ j ∈ s, g i = g j → i = j) ∨ ∀ d < q, d ∈ s.map g) := by
  by_cases listo : (∀ i ∈ s, ∀ j ∈ s, f i = f j → i = j) ∨ ∀ d < q, d ∈ s.map f
  · exact ⟨f, cota, fun _ _ _ _ h => h, listo⟩
  simp only [not_or, Classical.not_forall] at listo
  obtain ⟨⟨i, hi, j, hj, igual, ne⟩, d, hd, libre⟩ := listo
  let g x := if x = i then d else f x
  have antes (x : Nat) (hx : x ∈ s) : f x ≠ d := by
    intro eq
    exact libre (List.mem_map.mpr ⟨x, hx, eq⟩)
  have conserva : ∀ a ∈ s, ∀ b ∈ s, g a = g b → f a = f b := by
    intro a ha b hb
    have := antes a ha
    have := antes b hb
    unfold g
    grind
  have menos : (libres q s g).length < (libres q s f).length := by
    have imagen (x : Nat) : x ∈ s.map g ↔ x = d ∨ x ∈ s.map f := by
      simp only [List.mem_map]
      constructor
      · rintro ⟨a, ha, rfl⟩
        by_cases h : a = i
        · exact .inl (ite_eq_left h)
        · exact .inr ⟨a, ha, (ite_eq_right h).symm⟩
      · rintro (rfl | ⟨a, ha, rfl⟩)
        · exact ⟨i, hi, ite_eq_left rfl⟩
        · by_cases h : a = i
          · subst a
            exact ⟨j, hj, (ite_eq_right (Ne.symm ne)).trans igual.symm⟩
          · exact ⟨a, ha, ite_eq_right h⟩
    have eq : libres q s g = (libres q s f).filter (fun x => decide (x ≠ d)) := by
      unfold libres
      rw [List.filter_filter]
      apply List.filter_congr
      intro x _
      simp [imagen, not_or]
    rw [eq]
    exact List.length_filter_lt_length_iff_exists.mpr ⟨d, List.mem_filter.mpr ⟨List.mem_range.mpr hd, decide_eq_true libre⟩, by simp⟩
  obtain ⟨h, bh, rh, ok⟩ := repartir q s g (by intro a; unfold g; split; exact hd; exact cota a)
  exact ⟨h, bh, fun a ha b hb eq => conserva a ha b hb (rh a ha b hb eq), ok⟩
termination_by (libres q s f).length

private def grupo (s : List Nat) (g : Nat → Nat) (d : Nat) :=
  s.filter (fun i => g i == d)

private theorem ancho {s : List Nat} (hs : s.Nodup) {g : Nat → Nat} {q : Nat}
    (ok : (∀ i ∈ s, ∀ j ∈ s, g i = g j → i = j) ∨ ∀ d < q, d ∈ s.map g) (d : Nat) :
    (grupo s g d).length ≤ 1 ∨ (grupo s g d).length + (q-1) ≤ s.length := by
  rcases ok with inj | todos
  · left
    by_cases h : ∃ i ∈ s, g i = d
    · obtain ⟨i, hi, rfl⟩ := h
      have sub : grupo s g (g i) ⊆ [i] := by
        intro j hj
        obtain ⟨mem, eq⟩ := List.mem_filter.mp hj
        exact List.mem_singleton.mpr (inj j mem i hi (eq_of_beq eq))
      exact (hs.sublist List.filter_sublist).length_le_of_subset sub
    · have vacio : grupo s g d = [] := by
        apply List.filter_eq_nil_iff.mpr
        exact fun i hi e => h ⟨i, hi, eq_of_beq e⟩
      simp [vacio]
  · right
    let otros := s.filter (fun i => decide ¬(g i == d) = true)
    have sub : (List.range q).erase d ⊆ otros.map g := by
      intro r hr
      obtain ⟨ne, mem⟩ := List.nodup_range.mem_erase_iff.mp hr
      obtain ⟨i, hi, rfl⟩ := List.mem_map.mp (todos r (List.mem_range.mp mem))
      exact List.mem_map.mpr ⟨i, List.mem_filter.mpr ⟨hi, by simp [ne]⟩, rfl⟩
    have le := (List.nodup_range.erase d).length_le_of_subset sub
    have lower : q-1 ≤ otros.length := by
      simpa using Nat.le_trans List.le_length_erase le
    have eq := List.length_eq_countP_add_countP (fun i => g i == d) (l := s)
    simp only [List.countP_eq_length_filter] at eq
    exact Nat.le_trans (Nat.add_le_add_left lower _) (Nat.le_of_eq eq.symm)

private theorem cociente {u v q n : Nat} (e : u % (q*n) = v % (q*n)) :
    u % q = v % q ∧ (u/q) % n = (v/q) % n := by
  constructor
  · simpa only [Nat.mod_mul_right_mod] using congrArg (· % q) e
  · simpa only [Nat.mod_mul_right_div_self] using congrArg (· / q) e

private theorem comprimir {q : Nat} (hq : 2 ≤ q) (h : Nat) (s : List Nat)
    (hs : s.Nodup) (tam : s.length ≤ 1 + h * (q-1)) (a : Nat → Nat) :
    ∃ c : Nat → Nat, (∀ i ∈ s, c i < q^h) ∧
      (∀ i ∈ s, ∀ j ∈ s, c i = c j → i = j) ∧
      (∀ i ∈ s, ∀ j ∈ s, ∀ t, c i % q^t = c j % q^t → a i % q^t = a j % q^t) := by
  induction h generalizing s a with
  | zero =>
    have uno (i : Nat) (hi : i ∈ s) (j : Nat) (hj : j ∈ s) : i = j := by
      cases s with
      | nil => simp at hi
      | cons x xs =>
        have : xs = [] := by apply List.eq_nil_of_length_eq_zero; simpa using tam
        subst xs
        exact (List.eq_of_mem_singleton hi).trans (List.eq_of_mem_singleton hj).symm
    exact ⟨fun _ => 0, by simp, fun i hi j hj _ => uno i hi j hj,
      fun i hi j hj _ _ => by rw [uno i hi j hj]⟩
  | succ h ih =>
    have pos : 0 < q := by omega
    obtain ⟨g, cot, refina, completo⟩ :=
      repartir q s (fun i => a i % q) (fun _ => Nat.mod_lt _ pos)
    have cabe (d : Nat) : (grupo s g d).length ≤ 1 + h * (q-1) := by
      have := ancho hs completo d
      rw [Nat.succ_mul] at tam
      omega
    obtain ⟨b, hb⟩ := Classical.axiomOfChoice (fun d =>
      ih (grupo s g d) (hs.sublist List.filter_sublist) (cabe d) (fun i => a i / q))
    let c i := g i + q * b (g i) i
    have mem (i : Nat) (hi : i ∈ s) : i ∈ grupo s g (g i) :=
      List.mem_filter.mpr ⟨hi, by simp⟩
    have modc (i : Nat) : c i % q = g i := by
      simp [c, Nat.mod_eq_of_lt (cot i)]
    have divc (i : Nat) : c i / q = b (g i) i := by
      simp [c, Nat.add_mul_div_left _ _ pos, Nat.div_eq_of_lt (cot i)]
    refine ⟨c, ?_, ?_, ?_⟩
    · intro i hi
      apply (Nat.div_lt_iff_lt_mul pos).mp
      rw [divc]
      exact (hb _).1 i (mem i hi)
    · intro i hi j hj eq
      have same : g i = g j := by rw [← modc, ← modc, eq]
      have e := congrArg (· / q) eq
      rw [divc, divc, same] at e
      exact (hb _).2.1 i (same ▸ mem i hi) j (mem j hj) e
    · intro i hi j hj t e
      cases t with
      | zero => simp [Nat.mod_one]
      | succ t =>
        rw [Nat.pow_succ'] at e ⊢
        obtain ⟨same, eq⟩ := cociente e
        rw [modc, modc] at same
        rw [divc, divc, same] at eq
        have rest := (hb _).2.2 i (same ▸ mem i hi) j (mem j hj) t eq
        rw [Nat.mod_mul, Nat.mod_mul (x := a j), rest, refina i hi j hj same]

def altura (k q : Nat) := if k ≤ 1 then 0 else (k-2)/(q-1) + 1

def Perfil (k : Nat) (c : Nat → Nat → Nat) : Prop :=
  ∀ q, 2 ≤ q →
    (∀ i < k, c q i < q ^ altura k q) ∧
    (∀ i < k, ∀ j < k, c q i = c q j → i = j) ∧
    (q ≥ k → ∀ i < k, c q i = i)

/-- Una sola familia acotada de códigos refina todos los niveles en cada base. -/
theorem reduccion (k : Nat) (a : Nat → Nat) :
    ∃ c, Perfil k c ∧ ∀ q, 2 ≤ q → ∀ i < k, ∀ j < k, ∀ t,
      c q i % q^t = c q j % q^t → a i % q^t = a j % q^t := by
  have localiza (q : Nat) : ∃ f : Nat → Nat, 2 ≤ q →
      (∀ i < k, f i < q ^ altura k q) ∧
      (∀ i < k, ∀ j < k, f i = f j → i = j) ∧
      (q ≥ k → ∀ i < k, f i = i) ∧
      ∀ i < k, ∀ j < k, ∀ t, f i % q^t = f j % q^t → a i % q^t = a j % q^t := by
    by_cases hq : 2 ≤ q
    · by_cases grande : q ≥ k
      · refine ⟨id, fun _ => ⟨?_, fun _ _ _ _ h => h, fun _ _ _ => rfl, ?_⟩⟩
        · intro i hi
          unfold altura
          split
          · simp; omega
          · exact Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le hi grande)
              (by simpa using Nat.pow_le_pow_right (by omega : q > 0) (Nat.succ_le_succ (Nat.zero_le ((k-2)/(q-1)))))
        · intro i hi j hj t e
          cases t with
          | zero => simp [Nat.mod_one]
          | succ t =>
            rw [Nat.pow_succ'] at e
            have eq := (cociente e).1
            simp only [id, Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le hi grande),
              Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le hj grande)] at eq
            rw [eq]
      · have tam : (List.range k).length ≤ 1 + altura k q * (q-1) := by
          have : k-2 < ((k-2)/(q-1)+1)*(q-1) := (Nat.div_lt_iff_lt_mul (by omega : 0 < q-1)).mp
            (Nat.lt_succ_self ((k-2)/(q-1)))
          simp only [altura, List.length_range, ite_eq_right (by omega : ¬k ≤ 1)]
          omega
        obtain ⟨f, cota, inj, refina⟩ := comprimir hq _ _ List.nodup_range tam a
        simp only [List.mem_range] at cota inj refina
        exact ⟨f, fun _ => ⟨cota, inj, fun h => (grande h).elim, refina⟩⟩
    · exact ⟨id, fun h => (hq h).elim⟩
  obtain ⟨c, hc⟩ := Classical.axiomOfChoice localiza
  exact ⟨c, fun q h => ⟨(hc q h).1, (hc q h).2.1, (hc q h).2.2.1⟩,
    fun q h => (hc q h).2.2.2⟩

#print axioms reduccion
end Erdos11
