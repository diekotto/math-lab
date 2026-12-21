module
public import Erdos155.Pesos

@[expose] public section
namespace Erdos155

def Realiza (m : Nat) (p : Nat → Nat) (d : Nat) :=
  ∃ i j, i < j ∧ j < m ∧ p j - p i = d

private theorem multiplo {m : Nat} {p : Nat → Nat} (h : Regla m p) (hm : 1 < m)
    (q : Nat) (filas : List Fila)
    (div : ∀ i ∈ List.range (m-1), q ∣ (filas.map fun w => carga m w i).sum) :
    q ∣ (filas.map fun w => w.1 * valor m p w.2).sum := by
  rw [identidad h hm]
  generalize List.range (m-1) = is at div ⊢
  induction is with
  | nil => simp
  | cons i is hi =>
    rw [List.map_cons,List.sum_cons]
    exact Nat.dvd_add (Nat.dvd_mul_right_of_dvd (div i (by simp)) _)
      (hi fun j hj => div j (by simp [hj]))

private theorem sinDistancia {m d : Nat} {p : Nat → Nat} (h : Regla m p)
    (pos : 0 < d) (cota : d ≤ 99) (falta : ¬ Realiza m p d) (codigo t : Nat)
    (ok : let r := (grupo m (1,codigo)).length
          2*t ≤ r*(r+1) ∨ 2*(t+99) ≤ (r+1)*(r+2)) :
    t ≤ valor m p codigo := by
  obtain ⟨nd,hp⟩ := propiedades h codigo
  have no : d ∉ distancias m p codigo := by
    intro hd
    obtain ⟨x,hx,e⟩ := List.mem_map.mp hd
    obtain ⟨ij,jm⟩ := indicesPar (List.mem_filter.mp hx).1
    exact falta ⟨x.1,x.2,ij,jm,e⟩
  have a := triangular _ nd hp
  have b := triangular _ (List.nodup_cons.mpr ⟨no,nd⟩) (by
    intro x hx
    rcases List.mem_cons.mp hx with e|hx
    · exact e.symm ▸ pos
    · exact hp x hx)
  unfold valor
  simp only [List.length_cons,List.sum_cons,distancias,List.length_map,Nat.add_assoc,Nat.reduceAdd] at a b ⊢
  dsimp only at ok
  omega

set_option Elab.async false
set_option maxRecDepth 8000
set_option maxHeartbeats 6000000

private theorem aritmetica (a b c e f g j k x y : Nat)
    (ha : 3 ≤ a) (hb : 21 ≤ b) (hc : 36 ≤ c) (he : 1653 ≤ e) (hf : 3486 ≤ f)
    (hg : 5896 ≤ g) (hj : 8286 ≤ j) (hk : 8812 ≤ k) (hx : 12462 ≤ x) (hy : 15477 ≤ y)
    (lim : 383*a + 82*b + 74*c + 2*e + 20*f + 6*g + 19*j + 9*k + 8*x + 18*y ≤ 1242*587)
    (par : 2 ∣ b) (suma : 2 ∣ a+j+k)
    (cinco : 5 ∣ 2*a+b+c+4*f+4*g+3*j+4*k+y) : False := by
  have h1 : 22 ≤ b := by omega
  have h2 : a = 3 ∧ b = 22 ∧ c = 36 ∧ f = 3486 ∧ j = 8286 ∧ y = 15477 := by omega
  have h3 : k = 8813 := by omega
  have h4 : g = 5896 := by omega
  omega

private def f2   := 0x10000000000000000000000000010
private def f6   := 0x21000000000000000000000000210
private def f8   := 0x21100000000000000000000001210
private def f57  := 0x43211222222222222222221143210
private def f83  := 0x54322333333333333333322543210
private def f108 := 0x65433444444444444444336543210
private def f128 := 0x65544555555555555554456543210
private def f132 := 0x76544555555555555554476543210
private def f157 := 0x87656666666666666665876543210
private def f175 := 0x98766777776677777669876543210

theorem noventaNueve {p : Nat → Nat} (h : Regla 29 p) (l : p 28 - p 0 ≤ 587)
    {d : Nat} (hd : 0 < d) (le : d ≤ 99) : Realiza 29 p d := by
  apply Classical.byContradiction
  intro no
  have min := sinDistancia h hd le no
  have lim := presupuesto h (by decide) 1242
    [(383,f2),(82,f6),(74,f8),(2,f57),(20,f83),(6,f108),(19,f128),(9,f132),(8,f157),(18,f175)]
    (by decide +kernel)
  have cap := Nat.le_trans lim (Nat.mul_le_mul_left 1242 l)
  have par := multiplo h (by decide) 2 [(1,f6)] (by decide +kernel)
  have suma := multiplo h (by decide) 2 [(1,f2),(1,f128),(1,f132)] (by decide +kernel)
  have cinco := multiplo h (by decide) 5
    [(2,f2),(1,f6),(1,f8),(4,f83),(4,f108),(3,f128),(4,f132),(1,f175)]
    (by decide +kernel)
  simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,Nat.add_zero,
    Nat.one_mul] at cap par suma cinco
  apply aritmetica _ _ _ _ _ _ _ _ _ _
    (min f2 3 (by decide +kernel)) (min f6 21 (by decide +kernel))
    (min f8 36 (by decide +kernel)) (min f57 1653 (by decide +kernel))
    (min f83 3486 (by decide +kernel)) (min f108 5896 (by decide +kernel))
    (min f128 8286 (by decide +kernel)) (min f132 8812 (by decide +kernel))
    (min f157 12462 (by decide +kernel)) (min f175 15477 (by decide +kernel))
  · simpa only [Nat.add_assoc] using cap
  · exact par
  · simpa only [Nat.add_assoc] using suma
  · simpa only [Nat.add_assoc] using cinco

end Erdos155
