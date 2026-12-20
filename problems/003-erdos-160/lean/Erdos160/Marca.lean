module

public import Erdos160.Seis

@[expose] public section
namespace Erdos160.Marca
open Seis

/-- El color de p aparece una sola vez en las 53 posiciones que siguen a s. -/
def Unica (c : Nat → Nat) (s p : Nat) : Prop :=
  ∀ i, 1 ≤ i → i ≤ 53 → c (s+i) = c (s+p) → i = p

/-- Premisa comprobada por los dos recorridos externos. -/
def SinMarca66 : Prop :=
  ∀ c, Colorea 66 7 c → ∀ s, s+53 ≤ 66 → ∀ p, p = 18 ∨ p = 36 → ¬ Unica c s p

theorem acotar (hm : SinMarca66) {c : Nat → Nat} {n s p : Nat}
    (h : Colorea n 7 c) (hs : s+53 ≤ n) (hp : p = 18 ∨ p = 36) (hu : Unica c s p) :
    n ≤ 65 := by
  apply Nat.le_of_not_gt
  intro hn
  let r := min s (n-66)
  have hr : r ≤ s ∧ r+66 ≤ n ∧ s-r+53 ≤ 66 := by unfold r; omega
  have hc : Colorea 66 7 (fun i => c (r+i)) := by
    constructor
    · exact fun i hi hi' => h.1 _ (by omega) (by omega)
    · intro a d ha hd hb
      simpa only [Nat.add_assoc] using h.2 (r+a) d (by omega) hd (by omega)
  apply hm _ hc (s-r) hr.2.2 p hp
  intro i hi hj e
  apply hu i hi hj
  simpa only [← Nat.add_assoc, Nat.add_sub_of_le hr.1] using e

def ejemplo : List Nat :=
  [0,1,2,2,3,1,3,4,1,2,4,5,6,6,3,5,3,4,2,6,1,6,2,1,6,2,5,5,1,2,1,
   3,4,3,5,4,4,0,6,3,5,3,6,1,2,4,2,6,1,5,3,1,3,2,2,5,0,4,0,6,1,4,3,5,0]

theorem alcanza65 : ∃ c, Colorea 65 7 c ∧ Unica c 2 36 := by
  refine ⟨pintar ejemplo, desdeLista (by decide +kernel), ?_⟩
  have test : ∀ i ∈ List.range 53,
      pintar ejemplo (2+(i+1)) = pintar ejemplo (2+36) → i+1 = 36 := by decide +kernel
  intro i hi hj
  simpa only [Nat.sub_add_cancel hi] using test (i-1) (List.mem_range.mpr (by omega))

theorem dosEnSetenta (hc : Exhaustiva datos) (hm : SinMarca66)
    {c : Nat → Nat} {n s : Nat} (h : Colorea n 7 c) (hs : s+70 ≤ n)
    (z : Nat) (hz : z < 7) :
    ∃ i j, 1 ≤ i ∧ i < j ∧ j ≤ 70 ∧ c (s+i) = z ∧ c (s+j) = z := by
  obtain ⟨i,hi,hi',he⟩ := todoTramo hc h (by omega) (s := s) (by omega) z hz
  obtain ⟨j,hj,hj',hf⟩ := todoTramo hc h (by omega) (s := s+17) (by omega) z hz
  apply Classical.byContradiction
  intro hno
  have solo (u : Nat) (ha : 1 ≤ u) (hb : u ≤ 70) (hu : c (s+u) = z) : u = i := by
    by_cases hlt : u < i
    · exact False.elim (hno ⟨u,i,ha,hlt,by omega,hu,he⟩)
    by_cases hgt : i < u
    · exact False.elim (hno ⟨i,u,hi,hgt,hb,he,hu⟩)
    omega
  have hij := solo (17+j) (by omega) (by omega) (by rwa [← Nat.add_assoc])
  let p := if i ≤ 35 then 18 else 36
  have hp : (p = 18 ∨ p = 36) ∧ p ≤ i ∧ i-p+53 ≤ 70 := by unfold p; split <;> omega
  have hu : Unica c (s+i-p) p := by
    intro k hk hk' eq
    rw [Nat.sub_add_cancel (by omega : p ≤ s+i),
        show s+i-p+k = s+(i-p+k) by omega] at eq
    have := solo (i-p+k) (by omega) (by omega) (eq.trans he)
    omega
  have := acotar hm h (by omega) hp.1 hu
  omega

#print axioms alcanza65
#print axioms acotar
#print axioms dosEnSetenta

end Erdos160.Marca
