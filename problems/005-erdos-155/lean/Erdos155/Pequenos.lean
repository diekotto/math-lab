module
public import Erdos155.Extremos

@[expose] public section
namespace Erdos155

def pares (m : Nat) := (List.range m).flatMap fun j => (List.range j).map fun i => (i,j)

theorem indicesPar {m : Nat} {x : Nat × Nat} (hx : x ∈ pares m) : x.1 < x.2 ∧ x.2 < m := by
  obtain ⟨j,hj,hx⟩ := List.mem_flatMap.mp hx
  obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
  exact ⟨List.mem_range.mp hi,List.mem_range.mp hj⟩

theorem sinRepetir (m : Nat) : (pares m).Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro j _
    apply List.pairwise_map.mpr
    exact List.Pairwise.imp_of_mem (fun _ _ ne eq => ne (congrArg Prod.fst eq))
      List.nodup_range
  · refine List.Pairwise.imp_of_mem ?_ List.nodup_range
    intro a b _ _ ne x hx y hy eq
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp hx
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp hy
    exact ne (congrArg Prod.snd eq)

theorem contar (m : Nat) (hm : 0 < m) : (pares m).length + 1 ≤ J m := by
  obtain ⟨p,h,hc⟩ := optimo m
  let d := fun x : Nat × Nat => p x.2 - p x.1
  have distintas : ((pares m).map d).Nodup := by
    apply List.pairwise_map.mpr
    refine List.Pairwise.imp_of_mem ?_ (sinRepetir m)
    intro x y hx hy ne eq
    obtain ⟨ij,jm⟩ := indicesPar hx
    obtain ⟨kl,lm⟩ := indicesPar hy
    obtain ⟨e,f⟩ := h.unica _ _ _ _ ij jm kl lm eq
    exact ne (Prod.ext e f)
  have sub : (pares m).map d ⊆ List.range' 1 (J m - 1) := by
    intro t ht
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp ht
    obtain ⟨ij,jm⟩ := indicesPar hx
    have := h.crece _ _ ij jm
    have := hc x.2 jm
    unfold d
    simp
    omega
  have c := distintas.length_le_of_subset sub
  rw [List.length_map, List.length_range'] at c
  have := indice m
  omega

abbrev Muestra (m n : Nat) (p : Nat → Nat) :=
  (∀ i : Fin m, p i < n) ∧
  (∀ i j : Fin m, i < j → p i < p j) ∧
  ∀ i j a b : Fin m, i < j → a < b → p j - p i = p b - p a → i = a ∧ j = b

theorem testigo {m n : Nat} (p : Nat → Nat) (h : Muestra m n p) : J m ≤ n := by
  refine cabe.mp ⟨p,⟨?_,?_⟩,fun i hi => h.1 ⟨i,hi⟩⟩
  · intro i j ij jm
    exact h.2.1 ⟨i,by omega⟩ ⟨j,jm⟩ ij
  · intro i j a b ij jm ab bm e
    have eq := h.2.2 ⟨i,by omega⟩ ⟨j,jm⟩ ⟨a,by omega⟩ ⟨b,bm⟩ ij ab e
    exact ⟨congrArg Fin.val eq.1, congrArg Fin.val eq.2⟩

theorem bajos (m : Nat) (lo : 4 ≤ m) (hi : m ≤ 7) : J (m-1)+3 ≤ J m := by
  have tres : J 3 ≤ 4 := testigo (fun i => [0,1,3][i]!) (by decide +kernel)
  have cuatro : J 4 ≤ 7 := testigo (fun i => [0,1,4,6][i]!) (by decide +kernel)
  have cinco : J 5 ≤ 13 := testigo (fun i => [0,1,4,10,12][i]!) (by decide +kernel)
  have seis : J 6 ≤ 18 := testigo (fun i => [0,1,4,10,12,17][i]!) (by decide +kernel)
  have c : 7 ≤ J 4 := contar 4 (by decide)
  have d : 11 ≤ J 5 := contar 5 (by decide)
  have e : 16 ≤ J 6 := contar 6 (by decide)
  have f : 22 ≤ J 7 := contar 7 (by decide)
  have : m = 4 ∨ m = 5 ∨ m = 6 ∨ m = 7 := by omega
  rcases this with rfl|rfl|rfl|rfl <;> simp only [Nat.reduceSub] <;> omega

end Erdos155
