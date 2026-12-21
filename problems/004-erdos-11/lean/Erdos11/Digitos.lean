module

public import Std

@[expose] public section
namespace Erdos11

private def libres (q : Nat) (s : List Nat) (g : Nat → Nat) :=
  (List.range q).filter fun d => d ∉ s.map g

-- Si falta un dígito, separamos una etiqueta de un grupo repetido.
private theorem repartir (mueve : Nat → Prop) (q : Nat) (s : List Nat) (f : Nat → Nat) (cota : ∀ i, f i < q) :
    ∃ g : Nat → Nat, (∀ i, g i < q) ∧ (∀ i, ¬mueve i → g i = f i) ∧
      (∀ i ∈ s, ∀ j ∈ s, g i = g j → f i = f j) ∧
      ((∀ i ∈ s, mueve i → ∀ j ∈ s, g i = g j → i = j) ∨ ∀ d < q, d ∈ s.map g) := by
  by_cases listo : (∀ i ∈ s, mueve i → ∀ j ∈ s, f i = f j → i = j) ∨ ∀ d < q, d ∈ s.map f
  · exact ⟨f, cota, fun _ _ => rfl, fun _ _ _ _ h => h, listo⟩
  simp only [not_or, Classical.not_forall] at listo
  obtain ⟨⟨i, hi, movil, j, hj, igual, ne⟩, d, hd, libre⟩ := listo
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
  obtain ⟨h, bh, fija, rh, ok⟩ := repartir mueve q s g (by intro a; unfold g; split; exact hd; exact cota a)
  exact ⟨h, bh, fun a ha => (fija a ha).trans (ite_eq_right (fun (e : a = i) => ha (e.symm ▸ movil))),
    fun a ha b hb eq => conserva a ha b hb (rh a ha b hb eq), ok⟩
termination_by (libres q s f).length

private def grupo (s : List Nat) (g : Nat → Nat) (d : Nat) :=
  s.filter (fun i => g i == d)

private theorem ancho {s : List Nat} (hs : s.Nodup) {g : Nat → Nat} {q : Nat}
    {mueve : Nat → Prop}
    (ok : (∀ i ∈ s, mueve i → ∀ j ∈ s, g i = g j → i = j) ∨ ∀ d < q, d ∈ s.map g)
    (d i : Nat) (hi : i ∈ grupo s g d) (mi : mueve i) :
    (grupo s g d).length ≤ 1 ∨ (grupo s g d).length + (q-1) ≤ s.length := by
  rcases ok with inj | todos
  · left
    obtain ⟨mem, eq⟩ := List.mem_filter.mp hi
    have sub : grupo s g d ⊆ [i] := by
      intro j hj
      obtain ⟨m, e⟩ := List.mem_filter.mp hj
      exact List.mem_singleton.mpr (inj i mem mi j m ((eq_of_beq eq).trans (eq_of_beq e).symm)).symm
    exact (hs.sublist List.filter_sublist).length_le_of_subset sub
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

private theorem comprimir (mueve : Nat → Prop) {q : Nat} (hq : 2 ≤ q) (h : Nat) (s : List Nat)
    (hs : s.Nodup) (tam : ∀ i ∈ s, mueve i → s.length ≤ 1 + h * (q-1)) (a : Nat → Nat) :
    ∃ c : Nat → Nat, (∀ i ∈ s, mueve i → c i < q^h) ∧
      (∀ i ∈ s, ¬mueve i → c i = a i) ∧
      (∀ i ∈ s, mueve i → ∀ j ∈ s, c i % q^h = c j % q^h → i = j) ∧
      (∀ i ∈ s, ∀ j ∈ s, ∀ t, c i % q^t = c j % q^t → a i % q^t = a j % q^t) := by
  classical
  induction h generalizing s a with
  | zero =>
    have uno (i : Nat) (hi : i ∈ s) (mi : mueve i) (j : Nat) (hj : j ∈ s) : i = j := by
      have le := tam i hi mi
      cases s with
      | nil => simp at hi
      | cons x xs =>
        have : xs = [] := by apply List.eq_nil_of_length_eq_zero; simpa using le
        subst xs
        exact (List.eq_of_mem_singleton hi).trans (List.eq_of_mem_singleton hj).symm
    refine ⟨fun i => if mueve i then 0 else a i, fun _ _ m => by simp [m],
      fun _ _ m => ite_eq_right m, fun i hi mi j hj _ => uno i hi mi j hj, ?_⟩
    intro i hi j hj t e
    by_cases mi : mueve i
    · rw [uno i hi mi j hj]
    by_cases mj : mueve j
    · rw [uno j hj mj i hi]
    simpa [mi, mj] using e
  | succ h ih =>
    have pos : 0 < q := by omega
    obtain ⟨g, cot, fija, refina, completo⟩ :=
      repartir mueve q s (fun i => a i % q) (fun _ => Nat.mod_lt _ pos)
    have cabe (d : Nat) (i : Nat) (hi : i ∈ grupo s g d) (mi : mueve i) :
        (grupo s g d).length ≤ 1 + h * (q-1) := by
      have bound := tam i (List.mem_filter.mp hi).1 mi
      have := ancho hs completo d i hi mi
      rw [Nat.succ_mul] at bound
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
    refine ⟨c, ?_, ?_, ?_, ?_⟩
    · intro i hi mi
      apply (Nat.div_lt_iff_lt_mul pos).mp
      rw [divc]
      exact (hb _).1 i (mem i hi) mi
    · intro i hi fijo
      unfold c
      rw [(hb _).2.1 i (mem i hi) fijo, fija i fijo, Nat.mod_add_div]
    · intro i hi mi j hj eq
      rw [Nat.pow_succ'] at eq
      obtain ⟨same, e⟩ := cociente eq
      rw [modc, modc] at same
      rw [divc, divc, same] at e
      exact (hb _).2.2.1 i (same ▸ mem i hi) mi j (mem j hj) e
    · intro i hi j hj t e
      cases t with
      | zero => simp [Nat.mod_one]
      | succ t =>
        rw [Nat.pow_succ'] at e ⊢
        obtain ⟨same, eq⟩ := cociente e
        rw [modc, modc] at same
        rw [divc, divc, same] at eq
        have rest := (hb _).2.2.2 i (same ▸ mem i hi) j (mem j hj) t eq
        rw [Nat.mod_mul, Nat.mod_mul (x := a j), rest, refina i hi j hj same]

def altura (k q : Nat) := if k ≤ 1 then 0 else (k-2)/(q-1) + 1

/-- En cada base los exponentes fijos se conservan literalmente. Cada etiqueta
    móvil se separa de todas las demás a la altura de A2. -/
theorem reduccionFijas (mueve : Nat → Prop) (k q : Nat) (hq : 2 ≤ q) (a : Nat → Nat) :
    ∃ c : Nat → Nat, (∀ i < k, mueve i → c i < q ^ altura k q) ∧
      (∀ i < k, ¬mueve i → c i = a i) ∧
      (∀ i < k, mueve i → ∀ j < k, c i % q ^ altura k q = c j % q ^ altura k q → i = j) ∧
      (∀ i < k, ∀ j < k, ∀ t, c i % q^t = c j % q^t → a i % q^t = a j % q^t) := by
  have tam : (List.range k).length ≤ 1 + altura k q * (q-1) := by
    have : k-2 < ((k-2)/(q-1)+1)*(q-1) := (Nat.div_lt_iff_lt_mul (by omega : 0 < q-1)).mp
      (Nat.lt_succ_self ((k-2)/(q-1)))
    simp only [altura, List.length_range]
    split <;> omega
  simpa only [List.mem_range] using
    comprimir mueve hq (altura k q) (List.range k) List.nodup_range (fun _ _ _ => tam) a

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
      · obtain ⟨f, cota, _, inj, refina⟩ := reduccionFijas (fun _ => True) k q hq a
        exact ⟨f, fun _ => ⟨fun i hi => cota i hi trivial,
          fun i hi j hj e => inj i hi trivial j hj (congrArg (· % q ^ altura k q) e),
          fun h => (grande h).elim, refina⟩⟩
    · exact ⟨id, fun h => (hq h).elim⟩
  obtain ⟨c, hc⟩ := Classical.axiomOfChoice localiza
  exact ⟨c, fun q h => ⟨(hc q h).1, (hc q h).2.1, (hc q h).2.2.1⟩,
    fun q h => (hc q h).2.2.2⟩

#print axioms reduccionFijas
#print axioms reduccion
end Erdos11
