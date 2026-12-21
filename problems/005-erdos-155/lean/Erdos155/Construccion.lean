module
public import Erdos155.Pequenos

@[expose] public section
namespace Erdos155

def frescas : List Nat → Nat → Bool
  | [],_ => true
  | x :: xs, s => if s.testBit x then false else frescas xs (s ||| 2^x)

private theorem sinDuplicados (l : List Nat) (s : Nat) (h : frescas l s = true) :
    l.Nodup ∧ ∀ x ∈ l, s.testBit x = false := by
  induction l generalizing s with
  | nil => simp
  | cons a l ih =>
    rw [frescas] at h
    split at h
    · contradiction
    next e =>
      obtain ⟨hl,hs⟩ := ih _ h
      simp only [Nat.testBit_or,Nat.testBit_two_pow,Bool.or_eq_false_iff,
        decide_eq_false_iff_not] at hs
      refine ⟨List.nodup_cons.mpr ⟨fun ha => (hs a ha).2 rfl,hl⟩,?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl|hx
      · exact Bool.eq_false_iff.mpr e
      · exact (hs x hx).1

private theorem inyectiva {l : List (Nat × Nat)} {d : Nat × Nat → Nat}
    (nd : (l.map d).Nodup) {x y : Nat × Nat} (hx : x ∈ l) (hy : y ∈ l) (eq : d x = d y) :
    x = y := by
  induction l with
  | nil => simp at hx
  | cons a l ih =>
    rw [List.map_cons,List.nodup_cons] at nd
    rw [List.mem_cons] at hx hy
    rcases hx with e|hx <;> rcases hy with f|hy
    · exact e.trans f.symm
    · exact False.elim (nd.1 (List.mem_map.mpr ⟨_,hy,eq.symm.trans (congrArg d e)⟩))
    · exact False.elim (nd.1 (List.mem_map.mpr ⟨_,hx,eq.trans (congrArg d f)⟩))
    · exact ih nd.2 hx hy

def marca (xs : List Nat) (i : Nat) := xs[i]?.getD 0

def certifica (m N : Nat) (xs : List Nat) :=
  let p := marca xs
  ((List.range m).all fun i => p i < N) &&
  ((pares m).all fun x => p x.1 < p x.2) &&
  frescas ((pares m).map fun x => p x.2 - p x.1) 0

theorem construye (m N : Nat) (xs : List Nat) (ok : certifica m N xs = true) :
    J m ≤ N := by
  simp only [certifica,Bool.and_eq_true,List.all_eq_true,decide_eq_true_eq] at ok
  have par (i j : Nat) (ij : i < j) (jm : j < m) : (i,j) ∈ pares m :=
    List.mem_flatMap.mpr ⟨j,List.mem_range.mpr jm,List.mem_map.mpr ⟨i,List.mem_range.mpr ij,rfl⟩⟩
  refine cabe.mp ⟨marca xs,⟨fun i j ij jm => ok.1.2 _ (par i j ij jm),?_⟩,
    fun i hi => ok.1.1 i (List.mem_range.mpr hi)⟩
  intro i j k l ij jm kl lm eq
  have nd := (sinDuplicados _ _ ok.2).1
  have e := inyectiva nd (par i j ij jm) (par k l kl lm) eq
  exact Prod.mk.inj e

end Erdos155
