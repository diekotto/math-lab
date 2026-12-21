module

public import Std

@[expose] public section
namespace Erdos11

abbrev Bloques := Nat → Nat → Nat

-- Un residuo por primo del corte. Fuera del corte fijamos cero.
def Fallos (k : Nat) (s : List Nat) (f : Bloques) :=
  { x : Nat → Nat // (∀ p ∈ s, x p < p^2) ∧ (∀ p ∉ s, x p = 0) ∧
    ∀ i < k, ∃ p ∈ s, x p = f p i }

def RefinaEn (k p : Nat) (f g : Bloques) :=
  ∀ i < k, ∀ j < k, f p i = f p j → g p i = g p j

private theorem paso {k p : Nat} {s : List Nat} {f g : Bloques}
    (cota : ∀ i < k, g p i < p^2) (refina : RefinaEn k p f g)
    (igual : ∀ r, r ≠ p → g r = f r) :
    ∃ F : Fallos k s f → Fallos k s g, Function.Injective F := by
  let fuera (x : Fallos k s f) (i : Nat) := ∃ r ∈ s, r ≠ p ∧ x.val r = f r i
  have forzado (x : Fallos k s f) (i : Nat) (hi : i < k) (h : ¬fuera x i) :
      p ∈ s ∧ x.val p = f p i := by
    obtain ⟨r, hr, e⟩ := x.property.2.2 i hi
    by_cases ne : r ≠ p
    · exact (h ⟨r, hr, ne, e⟩).elim
    · rw [← Classical.byContradiction ne]
      exact ⟨hr, e⟩
  have cambia (x : Fallos k s f) : ∃ y : Fallos k s g,
      (∀ r, r ≠ p → y.val r = x.val r) ∧ ((∀ i < k, fuera x i) → y.val p = x.val p) := by
    by_cases fin : ∀ i < k, fuera x i
    · refine ⟨⟨x.val, x.property.1, x.property.2.1, ?_⟩, fun _ _ => rfl, fun _ => rfl⟩
      intro i hi
      obtain ⟨r, hr, ne, e⟩ := fin i hi
      exact ⟨r, hr, by rw [igual r ne]; exact e⟩
    · simp only [Classical.not_forall] at fin
      obtain ⟨i, hi, h⟩ := fin
      obtain ⟨hp, e⟩ := forzado x i hi h
      let y r := if r = p then g p i else x.val r
      refine ⟨⟨y, ?_, ?_, ?_⟩, fun r ne => ite_eq_right ne, fun t => (h (t i hi)).elim⟩
      · intro r hr
        by_cases eq : r = p
        · subst r; simpa [y] using cota i hi
        · simpa [y, eq] using x.property.1 r hr
      · intro r hr
        have ne : r ≠ p := fun eq => hr (eq ▸ hp)
        rw [show y r = x.val r from ite_eq_right ne]
        exact x.property.2.1 r hr
      · intro j hj
        by_cases otro : fuera x j
        · obtain ⟨r, hr, ne, hrj⟩ := otro
          exact ⟨r, hr, by rw [igual r ne, show y r = x.val r from ite_eq_right ne, hrj]⟩
        · have eq := refina i hi j hj (e.symm.trans (forzado x j hj otro).2)
          exact ⟨p, hp, by simp [y, eq]⟩
  obtain ⟨F, hF⟩ := Classical.axiomOfChoice cambia
  refine ⟨F, ?_⟩
  intro x z eq
  have otros (r : Nat) (ne : r ≠ p) : x.val r = z.val r := by
    rw [← (hF x).1 r ne, eq, (hF z).1 r ne]
  have iff (i : Nat) : fuera x i ↔ fuera z i := by
    unfold fuera
    exact ⟨fun ⟨r, hr, ne, e⟩ => ⟨r, hr, ne, (otros r ne).symm.trans e⟩,
           fun ⟨r, hr, ne, e⟩ => ⟨r, hr, ne, (otros r ne).trans e⟩⟩
  apply Subtype.ext
  funext r
  by_cases ne : r ≠ p
  · exact otros r ne
  rw [Classical.byContradiction ne]
  by_cases fin : ∀ i < k, fuera x i
  · rw [← (hF x).2 fin, eq, (hF z).2 (fun i hi => (iff i).mp (fin i hi))]
  · simp only [Classical.not_forall] at fin
    obtain ⟨i, hi, h⟩ := fin
    exact (forzado x i hi h).2.trans (forzado z i hi (mt (iff i).mpr h)).2.symm

/-- Al refinar, los fallos de la nueva criba se inyectan en los de la antigua. -/
theorem menosFallos {k : Nat} {s : List Nat} {f g : Bloques}
    (cota : ∀ p ∈ s, ∀ i < k, g p i < p^2) (refina : ∀ p ∈ s, RefinaEn k p f g) :
    ∃ F : Fallos k s f → Fallos k s g, Function.Injective F := by
  suffices aux : ∀ l : List Nat, l ⊆ s → ∀ u : Bloques, (∀ p ∈ s, RefinaEn k p u g) →
      (∀ p ∈ s, p ∉ l → u p = g p) →
      ∃ F : Fallos k s u → Fallos k s g, Function.Injective F from
    aux s (fun _ h => h) f refina (fun _ h ne => (ne h).elim)
  intro l
  induction l with
  | nil =>
    intro _ u _ h
    refine ⟨fun x => ⟨x.val, x.property.1, x.property.2.1, ?_⟩,
      fun _ _ e => Subtype.ext (congrArg (fun y : Fallos k s g => y.val) e)⟩
    intro i hi
    obtain ⟨p, hp, e⟩ := x.property.2.2 i hi
    exact ⟨p, hp, by rw [← h p hp (by simp), e]⟩
  | cons p l ih =>
    intro sub u ref eq
    have hp := sub List.mem_cons_self
    let v q := if q = p then g q else u q
    obtain ⟨F, hf⟩ := paso (f := u) (g := v) (p := p) (s := s) (k := k)
      (by simpa [v] using cota p hp) (by simpa [RefinaEn, v] using ref p hp)
      (fun r ne => ite_eq_right ne)
    have rv (q : Nat) (hq : q ∈ s) : RefinaEn k q v g := by
      by_cases e : q = p
      · simp [RefinaEn, v, e]
      · simpa [RefinaEn, v, e] using ref q hq
    have ev (q : Nat) (hq : q ∈ s) (ne : q ∉ l) : v q = g q := by
      unfold v
      split
      · rfl
      · exact eq q hq (by simp_all)
    obtain ⟨G, hg⟩ := ih (fun _ h => sub (List.mem_cons_of_mem _ h)) v rv ev
    exact ⟨G ∘ F, hg.comp hf⟩

#print axioms menosFallos
end Erdos11
