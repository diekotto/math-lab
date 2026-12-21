module

public import Erdos11.Modulos

@[expose] public section
namespace Erdos11

/-- El factor que sigue faltando para provocar una colisión. -/
def falta (d m : Nat) := d / d.gcd m

theorem colision {d : Nat} (hd : 0 < d) (m n : Nat) :
    d ∣ m*n ↔ falta d m ∣ n := by
  rw [falta, Nat.div_dvd_iff_dvd_mul (Nat.gcd_dvd_left d m) (Nat.gcd_pos_of_pos_left m hd),
      Nat.dvd_gcd_mul_iff_dvd_mul]

theorem colisionPrima {d q : Nat} (hd : 0 < d) (hq : Primo q) {g : Nat}
    (nuevo : ¬d ∣ g) : d ∣ g*q ↔ falta d g = q := by
  rw [colision hd]
  refine ⟨fun h => (hq.2 _ h).resolve_left ?_, fun e => e ▸ Nat.dvd_refl q⟩
  intro uno
  have h := (colision hd g 1).mpr (by simp [uno])
  exact nuevo (by simpa using h)

theorem amplia {d g m q : Nat} (hd : 0 < d) (hq : Primo q) (hm : 0 < m)
    (div : g ∣ m) (grande : m < q) (nuevo : ¬d ∣ g) (choque : d ∣ g*q) :
    d ∣ m*q ∧ ¬d ∣ m := by
  refine ⟨Nat.dvd_trans choque (Nat.mul_dvd_mul_right div q), fun dm => ?_⟩
  have qd : q ∣ d := by
    rw [← (colisionPrima hd hq nuevo).mp choque, falta]
    exact Nat.div_dvd_of_dvd (Nat.gcd_dvd_left d g)
  exact (Nat.not_le_of_lt grande) (Nat.le_of_dvd hm (Nat.dvd_trans qd dm))

open Classical in
noncomputable def exigido (T : Nat → Prop) (g : Nat) :=
  ((List.range (g+1)).filter (fun d => decide (T d ∧ d ∣ g))).foldr Nat.lcm 1

private theorem multiplo (l : List Nat) (x : Nat) :
    l.foldr Nat.lcm 1 ∣ x ↔ ∀ d ∈ l, d ∣ x := by
  induction l with
  | nil => simp
  | cons a l ih => simp [Nat.lcm_dvd_iff, ih]

theorem obligatorio (T : Nat → Prop) {g : Nat} (hg : 0 < g) (x : Nat) :
    exigido T g ∣ x ↔ ∀ d, T d → d ∣ g → d ∣ x := by
  classical
  rw [exigido, multiplo]
  constructor
  · intro h d hd dvd
    exact h d (List.mem_filter.mpr ⟨List.mem_range.mpr (Nat.lt_succ_of_le (Nat.le_of_dvd hg dvd)),
      decide_eq_true ⟨hd, dvd⟩⟩)
  · intro h d mem
    obtain ⟨a, b⟩ := of_decide_eq_true (List.mem_filter.mp mem).2
    exact h d a b

/-- Criterio exacto para una pareja, incluso con infinitos periodos. -/
theorem realizaPareja (T : Nat → Prop) (pos : ∀ d, T d → 0 < d)
    {g : Nat} (hg : 0 < g) (x : Nat) :
    (∀ d, T d → (d ∣ x ↔ d ∣ g)) ↔
      ∃ n, x = exigido T g * n ∧ ∀ d, T d → ¬d ∣ g → ¬falta d (exigido T g) ∣ n := by
  constructor
  · intro h
    obtain ⟨n, e⟩ := (obligatorio T hg x).mpr fun d hd => (h d hd).mpr
    refine ⟨n, e, fun d hd no dvd => no ((h d hd).mp ?_)⟩
    rw [e, colision (pos d hd)]
    exact dvd
  · rintro ⟨n, rfl, no⟩ d hd
    refine ⟨fun dv => Classical.byContradiction fun h => ?_, fun dv => ?_⟩
    · exact no d hd h ((colision (pos d hd) ..).mp dv)
    · exact (obligatorio T hg _).mp (Nat.dvd_mul_right _ n) d hd dv

/-- Una tabla de más de m etiquetas fuerza una pareja junta en m. -/
theorem parejaForzada (c : Nat → Nat → Nat) {m k : Nat} (hm : 0 < m) (hk : m < k) :
    ∃ i < k, ∃ j < k, i ≠ j ∧ Coinciden c m i j := by
  obtain ⟨a, _, _, copia⟩ := realizacion c m
  apply Classical.byContradiction
  intro no
  let l := (List.range k).map fun i => a i % m
  have dist : l.Nodup := List.pairwise_map.mpr (List.nodup_range.imp_of_mem
    (fun hi hj ne eq => no ⟨_, List.mem_range.mp hi, _, List.mem_range.mp hj,
      ne, (copia m hm (Nat.le_refl _) ..).mp eq⟩))
  have sub : l ⊆ List.range m := by
    intro x h
    obtain ⟨i, _, rfl⟩ := List.mem_map.mp h
    exact List.mem_range.mpr (Nat.mod_lt _ hm)
  have := dist.length_le_of_subset sub
  simp [l] at this
  omega

private theorem restaResiduo {m x y b : Nat} (hm : 0 < m)
    (hx : b ≤ x) (hy : b ≤ y) (e : x % m = y % m) :
    (x-b) % m = (y-b) % m := by
  have suma (z : Nat) (hz : b ≤ z) : (z-b) % m = (z+b*(m-1)) % m := by
    have mul : b*(m-1)+b = b*m := by
      rw [← Nat.mul_succ, show (m-1).succ = m by omega]
    rw [← Nat.add_mul_mod_self_right (z-b) b m, show z-b+b*m = z+b*(m-1) by omega]
  rw [suma x hx, suma y hy, Nat.add_mod, e, ← Nat.add_mod]

/-- Si las diferencias de la diagonal y las cruzadas tienen residuos disjuntos,
    hay como máximo dos pares por residuo del extremo superior. -/
theorem paresResiduo {m n : Nat} (hm : 0 < m)
    (alto bajo lado : Nat → Nat) (D : Nat → Prop)
    (orden : ∀ i < n, bajo i < alto i ∧ lado i < 2)
    (diag : ∀ i < n, D ((alto i-bajo i) % m))
    (cruz : ∀ i < n, ∀ j < n, i ≠ j → lado i = lado j → bajo j < alto i →
      ¬D ((alto i-bajo j) % m)) : n ≤ 2*m := by
  let color := fun i => alto i % m + lado i*m
  have cota (i) (hi : i < n) : color i < 2*m := by
    have h := (orden i hi).2
    have := Nat.mod_lt (alto i) hm
    rcases (by omega : lado i = 0 ∨ lado i = 1) with e|e <;> simp [color,e] <;> omega
  have evita (i j) (hi : i < n) (hj : j < n) (ne : i ≠ j)
      (e : color i = color j) (le : alto j ≤ alto i) : False := by
    have eq : alto i % m = alto j % m := by
      simpa only [color, Nat.add_mul_mod_self_right, Nat.mod_mod] using
        congrArg (· % m) e
    have l : lado i = lado j := by
      unfold color at e
      rw [eq] at e
      exact Nat.eq_of_mul_eq_mul_right hm (Nat.add_left_cancel e)
    have h := (orden j hj).1
    apply cruz i hi j hj ne l (by omega)
    rw [restaResiduo hm (by omega) (by omega) eq]
    exact diag j hj
  let xs := (List.range n).map color
  have dist : xs.Nodup := by
    apply List.pairwise_map.mpr
    apply List.nodup_range.imp_of_mem
    intro i j hi hj ne e
    have a := List.mem_range.mp hi
    have b := List.mem_range.mp hj
    rcases Nat.le_total (alto i) (alto j) with le|le
    · exact evita j i b a (Ne.symm ne) e.symm le
    · exact evita i j a b ne e le
  have sub : xs ⊆ List.range (2*m) := by
    intro x h
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp h
    exact List.mem_range.mpr (cota i (List.mem_range.mp hi))
  simpa [xs] using dist.length_le_of_subset sub

#print axioms paresResiduo
#print axioms colision
#print axioms colisionPrima
#print axioms amplia
#print axioms obligatorio
#print axioms realizaPareja
#print axioms parejaForzada
end Erdos11
