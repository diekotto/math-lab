module

public import Erdos160.Problema

@[expose] public section
namespace Erdos160.Bloques
set_option autoImplicit false

/-- Una progresión con t saltos usa a lo sumo k de los siete colores. -/
def Acotada (t k n d : Nat) : Prop :=
  ∃ (a : Nat) (c : Nat → Nat) (s : List Nat), 1 ≤ a ∧ 1 ≤ d ∧ a+t*d ≤ n ∧
    Colorea n 7 c ∧ s.length ≤ k ∧ ∀ j, j ≤ t → c (a+j*d) ∈ s

theorem recortar {t k n m d : Nat} (h : Acotada t k n d) (hm : t*d < m) (hmn : m ≤ n) :
    Acotada t k m d := by
  obtain ⟨a,c,s,ha,hd,hn,hc,hs,hp⟩ := h
  let r := min (a-1) (n-m)
  have he : r < a ∧ a+t*d ≤ r+m ∧ r+m ≤ n := by unfold r; omega
  refine ⟨a-r,fun i => c (r+i),s, by omega,hd,by omega,⟨?_,?_⟩,hs,?_⟩
  · intro i hi hj
    exact hc.1 _ (by omega) (by omega)
  · intro i k hi hk hb
    simpa only [Nat.add_assoc] using hc.2 (r+i) k (by omega) hk (by omega)
  · intro j hj
    change c (r+(a-r+j*d)) ∈ s
    rw [show r+(a-r+j*d) = a+j*d by omega]
    exact hp j hj

def decimales (n w : Nat) :=
  (List.range n).map fun i => (w / 10^(n-1-i)) % 10

theorem ejemplo (t k n d a w : Nat) (s : List Nat)
    (h : 1 ≤ a ∧ 1 ≤ d ∧ a+t*d ≤ n ∧ Prueba n 7 (decimales n w) ∧ s.length ≤ k ∧
      ∀ j ∈ List.range (t+1), pintar (decimales n w) (a+j*d) ∈ s) : Acotada t k n d := by
  obtain ⟨ha,hd,hn,hc,hs,hj⟩ := h
  exact ⟨a,_,s,ha,hd,hn,desdeLista hc,hs,fun i hi => hj i (List.mem_range.mpr (by omega))⟩

theorem acortar {t u k n d : Nat} (h : Acotada t k n d) (hu : u ≤ t) :
    Acotada u k n d := by
  obtain ⟨a,c,s,ha,hd,hb,hc,hs,hp⟩ := h
  have := Nat.mul_le_mul_right d hu
  exact ⟨a,c,s,ha,hd,by omega,hc,hs,fun i hi => hp i (Nat.le_trans hi hu)⟩

#print axioms ejemplo
#print axioms recortar
#print axioms acortar
end Erdos160.Bloques
