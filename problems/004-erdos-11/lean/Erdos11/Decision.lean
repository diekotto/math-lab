module

public import Std

@[expose] public section
namespace Erdos11

/-- Hay n valores no nulos, alternando signo a partir de s desde el índice i. -/
def Alterna (f : Nat → Int) (s : Int) (i : Nat) : Nat → Prop
  | 0 => True
  | n+1 => ∃ j, i ≤ j ∧ 0 < s * f j ∧ Alterna f (-s) (j+1) n

private theorem adelanta {f : Nat → Int} {s : Int} {i j n : Nat} (h : i ≤ j)
    (a : Alterna f s j n) : Alterna f s i n := by
  cases n with
  | zero => trivial
  | succ n =>
    obtain ⟨r, hr, pos, tail⟩ := a
    exact ⟨r, Nat.le_trans h hr, pos, tail⟩

private theorem salto {f g a : Nat → Int}
    (pos : ∀ n, 0 < a n) (paso : ∀ n, f (n+1) = a n * f n + g n)
    {i j : Nat} {s : Int} (le : i ≤ j) (ini : 0 < s*f i) (fin : 0 < -s*f j) :
    ∃ r, i ≤ r ∧ r < j ∧ 0 < -s*g r := by
  apply Classical.byContradiction
  intro no
  have persiste : 0 < s*f j := by
    clear fin
    induction le with
    | refl => exact ini
    | @step n le ih =>
      have anterior := ih (fun ⟨r, lo, hi, h⟩ => no ⟨r, lo, by omega, h⟩)
      have neg : ¬0 < -s*g n := fun h => no ⟨n, le, Nat.lt_succ_self n, h⟩
      rw [Int.neg_mul] at neg
      rw [paso, Int.mul_add, Int.mul_left_comm s]
      exact Int.add_pos_of_pos_of_nonneg (Int.mul_pos (pos n) anterior) (by omega)
  rw [Int.neg_mul] at fin
  omega

private theorem reduceSaltos {f g a : Nat → Int}
    (pos : ∀ n, 0 < a n) (paso : ∀ n, f (n+1) = a n * f n + g n)
    {s : Int} {i n : Nat} (ini : 0 < s*f i) (resto : Alterna f (-s) (i+1) n) :
    Alterna g (-s) i n := by
  induction n generalizing i s with
  | zero => trivial
  | succ n ih =>
    obtain ⟨j, hj, fin, mas⟩ := resto
    obtain ⟨r, hr, lt, h⟩ := salto pos paso (by omega) ini fin
    exact ⟨r, hr, h, adelanta lt (ih fin mas)⟩

/-- Producto de (p²-r) sin el denominador común. z n es el cuadrado siguiente. -/
def productoCorte (z : Nat → Int) (r : Nat) : Nat → Int
  | 0 => 1
  | n+1 => (z n - r)*productoCorte z r n

abbrev Terminos := List (Nat × Int)

def sumaCorte (z : Nat → Int) (l : Terminos) (n : Nat) :=
  (l.map fun (r,b) => b*productoCorte z r n).sum

def derivaCorte (t : Nat) (l : Terminos) : Terminos :=
  l.map fun (r,b) => (r, ((t : Int)-r)*b)

private theorem avanza (z : Nat → Int) (t : Nat) (l : Terminos) (n : Nat) :
    sumaCorte z l (n+1) = (z n - t)*sumaCorte z l n + sumaCorte z (derivaCorte t l) n := by
  induction l with
  | nil => simp [sumaCorte, derivaCorte]
  | cons h l ih =>
    obtain ⟨r,b⟩ := h
    simp only [sumaCorte, derivaCorte, List.map_cons, List.sum_cons, productoCorte] at ih ⊢
    grind

theorem pasoCorte (z : Nat → Int) (t : Nat) (b : Int) (l : Terminos) (n : Nat) :
    sumaCorte z ((t,b)::l) (n+1) =
      (z n - t)*sumaCorte z ((t,b)::l) n + sumaCorte z (derivaCorte t l) n := by
  rw [avanza z t]
  simp [sumaCorte, derivaCorte]

/-- Con m términos no hay una subsecuencia alternante de longitud m+1. -/
theorem cambiosCorte (z : Nat → Int) (l : Terminos)
    (grande : ∀ x ∈ l, ∀ n, (x.1 : Int) < z n) (s : Int) (i : Nat) :
    ¬Alterna (sumaCorte z l) s i (l.length+1) := by
  cases l with
  | nil => simp [Alterna, sumaCorte]
  | cons h l =>
    obtain ⟨t,b⟩ := h
    intro alt
    obtain ⟨j, _, ini, resto⟩ := alt
    have pos (n : Nat) : 0 < z n - t :=
      Int.sub_pos_of_lt (grande _ List.mem_cons_self n)
    have men : ∀ x ∈ derivaCorte t l, ∀ n, (x.1 : Int) < z n := by
      intro x hx n
      obtain ⟨y, hy, rfl⟩ := List.mem_map.mp hx
      exact grande y (List.mem_cons_of_mem _ hy) n
    apply cambiosCorte z (derivaCorte t l) men (-s) j
    simpa only [derivaCorte, List.length_map, List.length_cons] using
      reduceSaltos pos (pasoCorte z t b l) ini resto
termination_by l.length
decreasing_by subst_vars; simp [derivaCorte]

def Estable (f : Nat → Int) : Prop :=
  ∃ i, (∀ n ≥ i, 0 < f n) ∨ (∀ n ≥ i, f n < 0)

private theorem hereda {f g a : Nat → Int}
    (pos : ∀ n, 0 < a n) (paso : ∀ n, f (n+1) = a n * f n + g n)
    {i : Nat} (inc : ∀ n ≥ i, 0 < g n) : Estable f := by
  by_cases hay : ∃ j ≥ i, 0 < f j
  · obtain ⟨j, hj, hj'⟩ := hay
    refine ⟨j, .inl ?_⟩
    intro n hn
    induction hn with
    | refl => exact hj'
    | @step n le ih =>
      rw [paso]
      exact Int.add_pos_of_pos_of_nonneg (Int.mul_pos (pos n) ih)
        (Int.le_of_lt (inc n (Nat.le_trans hj le)))
  · refine ⟨i, .inr ?_⟩
    intro n hn
    apply Classical.byContradiction
    intro h
    apply hay
    refine ⟨n+1, by omega, ?_⟩
    rw [paso]
    have := Int.mul_nonneg (Int.le_of_lt (pos n)) (show 0 ≤ f n by omega)
    have := inc n hn
    omega

/-- El signo se estabiliza incluso si el límite normalizado vale cero. -/
theorem estabilizaCorte (z : Nat → Int) (l : Terminos) (hay : l ≠ [])
    (grande : ∀ x ∈ l, ∀ n, (x.1 : Int) < z n)
    (ordenada : l.Pairwise (fun a b => a.1 < b.1))
    (nz : ∀ x ∈ l, x.2 ≠ 0) : Estable (sumaCorte z l) := by
  cases l with
  | nil => contradiction
  | cons h l =>
    obtain ⟨t,b⟩ := h
    have pos (n : Nat) : 0 < z n - t :=
      Int.sub_pos_of_lt (grande _ List.mem_cons_self n)
    by_cases vacia : l = []
    · subst l
      have prod (n : Nat) : 0 < productoCorte z t n := by
        induction n with
        | zero => simp [productoCorte]
        | succ n ih => exact Int.mul_pos (pos n) ih
      have ne : b ≠ 0 := nz _ List.mem_cons_self
      refine ⟨0, ?_⟩
      simp only [sumaCorte, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Int.add_zero]
      by_cases positivo : 0 < b
      · exact .inl (fun n _ => Int.mul_pos positivo (prod n))
      · exact .inr (fun n _ => Int.mul_neg_of_neg_of_pos (by omega) (prod n))
    obtain ⟨men, ord⟩ := List.pairwise_cons.mp ordenada
    have cot : ∀ x ∈ derivaCorte t l, ∀ n, (x.1 : Int) < z n := by
      intro x hx n
      obtain ⟨y, hy, rfl⟩ := List.mem_map.mp hx
      exact grande y (List.mem_cons_of_mem _ hy) n
    have no : ∀ x ∈ derivaCorte t l, x.2 ≠ 0 := by
      intro x hx
      obtain ⟨⟨r,c⟩, hr, rfl⟩ := List.mem_map.mp hx
      have lt : t < r := men _ hr
      exact Int.mul_ne_zero (by omega) (nz _ (List.mem_cons_of_mem _ hr))
    obtain ⟨i, u|v⟩ := estabilizaCorte z (derivaCorte t l) (by simp [derivaCorte, vacia])
      cot (List.pairwise_map.mpr ord) no
    · exact hereda pos (pasoCorte z t b l) u
    · have neg (n : Nat) : -sumaCorte z ((t,b)::l) (n+1) =
            (z n - t)*(-sumaCorte z ((t,b)::l) n) + -sumaCorte z (derivaCorte t l) n := by
        rw [pasoCorte, Int.mul_neg]
        omega
      obtain ⟨j, x|x⟩ := hereda (f := fun n => -sumaCorte z ((t,b)::l) n)
        (g := fun n => -sumaCorte z (derivaCorte t l) n) pos neg
        (i := i) (fun n h => by have := v n h; omega)
      · exact ⟨j, .inr (fun n h => by have hx := x n h; dsimp at hx; omega)⟩
      · exact ⟨j, .inl (fun n h => by have hx := x n h; dsimp at hx; omega)⟩
termination_by l.length
decreasing_by subst_vars; simp [derivaCorte]

#print axioms estabilizaCorte
#print axioms pasoCorte
#print axioms cambiosCorte
end Erdos11
