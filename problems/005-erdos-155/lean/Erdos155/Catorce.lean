module
public import Erdos155.Pesos

@[expose] public section
namespace Erdos155

set_option Elab.async false
set_option maxRecDepth 8000
set_option maxHeartbeats 6000000

private def vector (u x v w : Nat) :=
  let t := 3-u
  let y := 11-x
  [u,x,x-u,v,v-u,v-x,w-y,w-t,y-t,w,y,t]

private theorem incompatibles : ∀ u ∈ [1,2], ∀ x ∈ List.range 12, ∀ v ∈ List.range 15,
    ∀ w ∈ List.range 15, u < x → 3-u < 11-x → x < v → 11-x < w →
      ¬ (vector u x v w).Nodup := by decide +kernel

def f2de56 := 0x10000000000000000000000000000000000000000000000000000010
def f6de56 := 0x21000000000000000000000000000000000000000000000000000210
def f14de56 := 0x32110000000000000000000000000000000000000000000000013210

private theorem tope {l : List Nat} (nd : l.Nodup) (pos : ∀ a ∈ l, 0 < a)
    (len : l.length = 14) (total : l.sum = 105) (a : Nat) (ha : a ∈ l) : a ≤ 14 := by
  have t := triangular (l.erase a) (nd.sublist List.erase_sublist)
    (fun z hz => pos z (List.erase_sublist.subset hz))
  rw [List.length_erase_of_mem ha,len] at t
  rw [(List.perm_cons_erase ha).sum_nat,List.sum_cons] at total
  omega

private theorem minimoInicial {p : Nat → Nat} (h : Regla 56 p) :
    488251 * 3 + 100960 * 22 + 92338 * 106 ≤
    488251 * valor 56 p f2de56 + 100960 * valor 56 p f6de56 + 92338 * valor 56 p f14de56 := by
  have crec (i j : Nat) (e : i < j) (r : j < 56) := h.crece i j e r
  have h01 := crec 0 1 (by decide) (by decide)
  have h12 := crec 1 2 (by decide) (by decide)
  have h23 := crec 2 3 (by decide) (by decide)
  have h52 := crec 52 53 (by decide) (by decide)
  have h53 := crec 53 54 (by decide) (by decide)
  have h54 := crec 54 55 (by decide) (by decide)
  have cota (c : Nat) (d : Nat) (e : (grupo 56 (1,c)).length = d) : d*(d+1) ≤ 2*valor 56 p c := by
    obtain ⟨nd,pos⟩ := propiedades h c
    have z := triangular _ nd pos
    simp only [valor,distancias,List.length_map,e] at z ⊢
    exact z
  have low2 := cota f2de56 2 (by decide +kernel)
  have low6 := cota f6de56 6 (by decide +kernel)
  have low14 := cota f14de56 14 (by decide +kernel)
  have g2 : grupo 56 (1,f2de56) = [(0,1),(54,55)] := by decide +kernel
  have g6 : grupo 56 (1,f6de56) = [(0,1),(0,2),(1,2),(53,54),(53,55),(54,55)] := by decide +kernel
  have g14 : grupo 56 (1,f14de56) =
    [(0,1),(0,2),(1,2),(0,3),(1,3),(2,3),(3,4),(51,52),
     (52,53),(52,54),(53,54),(52,55),(53,55),(54,55)] := by decide +kernel
  have v2 : valor 56 p f2de56 = (p 1 - p 0) + (p 55 - p 54) := by
    simp [valor,distancias,g2]
  have v6 : valor 56 p f6de56 = 2*((p 2 - p 0)+(p 55 - p 53)) := by
    simp [valor,distancias,g6]
    omega
  apply Classical.byContradiction
  intro small
  have sum : valor 56 p f14de56 = 105 := by omega
  obtain ⟨nd,pos⟩ := propiedades h f14de56
  have top := tope nd pos (by simp [distancias,g14]) sum
  simp only [distancias,g14,List.map_cons,List.map_nil] at top nd
  have v := top (p 3 - p 0) (by simp)
  have w := top (p 55 - p 52) (by simp)
  have b : p 1 - p 0 ∈ [1,2] := by
    simp
    omega
  have no := incompatibles (p 1 - p 0) b (p 2 - p 0) (List.mem_range.mpr (by omega))
    (p 3 - p 0) (List.mem_range.mpr (by omega)) (p 55 - p 52) (List.mem_range.mpr (by omega))
    (by omega) (by omega) (by omega) (by omega)
  apply no
  unfold vector
  dsimp only
  rw [show p 2 - p 0 - (p 1 - p 0) = p 2 - p 1 by omega,
      show p 3 - p 0 - (p 1 - p 0) = p 3 - p 1 by omega,
      show p 3 - p 0 - (p 2 - p 0) = p 3 - p 2 by omega,
      show 3 - (p 1 - p 0) = p 55 - p 54 by omega,
      show 11 - (p 2 - p 0) = p 55 - p 53 by omega,
      show p 55 - p 52 - (p 55 - p 53) = p 53 - p 52 by omega,
      show p 55 - p 52 - (p 55 - p 54) = p 54 - p 52 by omega,
      show p 55 - p 53 - (p 55 - p 54) = p 54 - p 53 by omega]
  exact List.Nodup.sublist (by
    simp only [List.cons_sublist_cons]
    exact .cons _ (.cons _ (.refl _))) nd

private theorem otras {p : Nat → Nat} (h : Regla 56 p) (xs : List Fila) :
    (xs.map (minimoFila 56)).sum ≤ 2 * (xs.map fun w => w.1 * valor 56 p w.2).sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨nd,pos⟩ := propiedades h a.2
    have low := Nat.mul_le_mul_left a.1 (triangular _ nd pos)
    simp only [distancias,List.length_map,Nat.mul_left_comm a.1 2] at low
    rw [List.map_cons,List.sum_cons,List.map_cons,List.sum_cons,Nat.mul_add]
    exact Nat.add_le_add low ih

def primeras56 : List Fila := [(488251,f2de56),(100960,f6de56),(92338,f14de56)]

theorem cota56 (filas : List Fila) (primeras : filas.take 3 = primeras56)
    (peso : ∀ i ∈ List.range 55, (filas.map fun w => carga 56 w i).sum ≤ 1476502)
    (total : 2*1476502*2420 <
      2*(488251*3 + 100960*22 + 92338*106) + ((filas.drop 3).map (minimoFila 56)).sum) :
    2422 ≤ J 56 := by
  obtain ⟨p,h,hc⟩ := optimo 56
  have cap := presupuesto h (by decide) 1476502 filas peso
  rw [← List.take_append_drop 3 filas, primeras] at cap
  have ini := minimoInicial h
  have fin := otras h (filas.drop 3)
  have top := hc 55 (by decide)
  simp only [primeras56,List.map_append,List.sum_append,List.map_cons,List.sum_cons,
    List.map_nil,List.sum_nil,Nat.add_zero,Nat.reduceSub] at cap
  omega

end Erdos155
