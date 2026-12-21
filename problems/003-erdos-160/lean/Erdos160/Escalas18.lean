module

public import Erdos160.Problema

@[expose] public section
namespace Erdos160.Escalas18
set_option autoImplicit false

/-- Alguna progresión de 18 lugares usa a lo sumo cuatro de los siete colores. -/
def Restringida (n d : Nat) : Prop :=
  ∃ (a : Nat) (c : Nat → Nat) (s : List Nat), 1 ≤ a ∧ 1 ≤ d ∧ a+17*d ≤ n ∧
    Colorea n 7 c ∧ s.length ≤ 4 ∧ ∀ j, j < 18 → c (a+j*d) ∈ s

/-- Estas cuatro exclusiones dependen de dos enumeraciones externas. -/
def Cortes : Prop :=
  ¬Restringida 71 1 ∧ ¬Restringida 69 2 ∧ ¬Restringida 73 3 ∧ ¬Restringida 73 4

theorem recortar {n m d : Nat} (h : Restringida n d) (hm : 17*d < m) (hmn : m ≤ n) :
    Restringida m d := by
  obtain ⟨a,c,s,ha,hd,hn,hc,hs,hp⟩ := h
  let r := min (a-1) (n-m)
  have he : r < a ∧ a+17*d ≤ r+m ∧ r+m ≤ n := by unfold r; omega
  refine ⟨a-r,fun i => c (r+i),s, by omega,hd,by omega,⟨?_,?_⟩,hs,?_⟩
  · intro i hi hj
    exact hc.1 _ (by omega) (by omega)
  · intro i k hi hk hb
    simpa only [Nat.add_assoc] using hc.2 (r+i) k (by omega) hk (by omega)
  · intro j hj
    change c (r+(a-r+j*d)) ∈ s
    rw [show r+(a-r+j*d) = a+j*d by omega]
    exact hp j hj

private def decimales (n w : Nat) :=
  (List.range n).map fun i => (w / 10^(n-1-i)) % 10

private theorem ejemplo (n d a w : Nat) (s : List Nat)
    (h : 1 ≤ a ∧ 1 ≤ d ∧ a+17*d ≤ n ∧ Prueba n 7 (decimales n w) ∧ s.length ≤ 4 ∧
      ∀ j ∈ List.range 18, pintar (decimales n w) (a+j*d) ∈ s) : Restringida n d := by
  obtain ⟨ha,hd,hn,hc,hs,hj⟩ := h
  exact ⟨a,_,s,ha,hd,hn,desdeLista hc,hs,fun i hi => hj i (List.mem_range.mpr hi)⟩

theorem alcanzadas :
    Restringida 70 1 ∧ Restringida 68 2 ∧ Restringida 72 3 ∧ Restringida 72 4 :=
  ⟨ejemplo 70 1 50 12310304154426165205253036614311466201203022533455141665464151641002
    [1,4,5,6] (by decide +kernel),
   ejemplo 68 2 26 120234151452204146306433260625510553432611431325060541316642026064
    [1,3,5,6] (by decide +kernel),
   ejemplo 72 3 10 1213450342353662165541105320540306642661552124324510306164125206033215
    [1,3,5,6] (by decide +kernel),
   ejemplo 72 4 1 1203453564261231400644532430552621316350115045066322140216343025012245
    [0,2,3,5] (by decide +kernel)⟩

theorem limites (hc : Cortes) {n d : Nat} (hd : d ≤ 4) :
    Restringida n d ↔ 17*d < n ∧
      ((d=1 ∧ n≤70) ∨ (d=2 ∧ n≤68) ∨ (d=3 ∧ n≤72) ∨ (d=4 ∧ n≤72)) := by
  obtain ⟨h1,h2,h3,h4⟩ := hc
  constructor
  · intro h
    have hh := h
    obtain ⟨a,_,_,ha,hp,hb,_⟩ := h
    refine ⟨by omega,?_⟩
    rcases (by omega : d=1 ∨ d=2 ∨ d=3 ∨ d=4) with rfl | rfl | rfl | rfl
    · have : n<71 := Nat.lt_of_not_ge fun t => h1 (recortar hh (by decide) t)
      omega
    · have : n<69 := Nat.lt_of_not_ge fun t => h2 (recortar hh (by decide) t)
      omega
    · have : n<73 := Nat.lt_of_not_ge fun t => h3 (recortar hh (by decide) t)
      omega
    · have : n<73 := Nat.lt_of_not_ge fun t => h4 (recortar hh (by decide) t)
      omega
  · rintro ⟨hm,h⟩
    obtain ⟨a,b,c,e⟩ := alcanzadas
    rcases h with ⟨rfl,t⟩ | ⟨rfl,t⟩ | ⟨rfl,t⟩ | ⟨rfl,t⟩
    · exact recortar a hm t
    · exact recortar b hm t
    · exact recortar c hm t
    · exact recortar e hm t

theorem cinco (hc : Cortes) {n : Nat} (h : 73 ≤ n) (hu : n ≤ 85) (d : Nat) :
    ¬Restringida n d := by
  intro t
  have hd : d ≤ 4 := by obtain ⟨_,_,_,_,_,_,_⟩ := t; omega
  have := (limites hc hd).mp t
  omega

#print axioms alcanzadas
#print axioms limites
#print axioms cinco
end Erdos160.Escalas18
