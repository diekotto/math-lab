module

public import Erdos160.Restricciones

@[expose] public section
namespace Erdos160.Pesos

abbrev Fila := Nat × Nat

structure Muestra where
  peso : Nat
  palabra : Nat
  excepciones : List Nat

/-- Una clave por comienzo y salto. Solo usamos excepciones como una cota superior. -/
def numero (r : Fila) := 100*r.2 + r.1
def reflejo (r : Fila) : Fila := (80 - (r.1 + 3*r.2), r.2)
def color (m : Muestra) (i : Nat) := m.palabra / 10^(79-i) % 10

abbrev Correcta (m : Muestra) : Prop :=
  (∀ i ∈ List.range 79, color m (i+1) < 7) ∧
  ∀ d ∈ List.range 27, d > 0 → ∀ i ∈ List.range (79 - 3*d),
    let a := i + 1
    3 ≤ [color m a, color m (a+d), color m (a+2*d), color m (a+3*d)].eraseDups.length ∨
      numero (a,d) ∈ m.excepciones

def parte (m : Muestra) (r : Fila) :=
  if numero r ∈ m.excepciones then m.peso else 0

def coste (m : Muestra) (r : Fila) := parte m r + parte m (reflejo r)
def carga (ms : List Muestra) (r : Fila) := (ms.map (fun m => coste m r)).sum

theorem directa {m : Muestra} (hm : Correcta m) {a d : Nat}
    (ha : 1 ≤ a) (hd : 1 ≤ d) (hf : a+3*d ≤ 79) :
    3 ≤ [color m a, color m (a+d), color m (a+2*d), color m (a+3*d)].eraseDups.length ∨
      numero (a,d) ∈ m.excepciones := by
  have h := hm.2 d (List.mem_range.mpr (by omega)) hd (a-1) (List.mem_range.mpr (by omega))
  rwa [show a-1+1 = a by omega] at h

theorem invertir : ∀ x ∈ List.range 7, ∀ y ∈ List.range 7, ∀ z ∈ List.range 7,
    ∀ t ∈ List.range 7, 3 ≤ [x,y,z,t].eraseDups.length → 3 ≤ [t,z,y,x].eraseDups.length := by
  decide +kernel

theorem suma (l : List Fila) (f g h : Fila → Nat) (he : ∀ r, f r = g r + h r) :
    (l.map f).sum = (l.map g).sum + (l.map h).sum := by
  induction l with
  | nil => rfl
  | cons r l ih =>
    simp only [List.map_cons, List.sum_cons, ih, he r]
    omega

theorem cabe (n : Nat) (l : List Nat) (h : n ∈ l) : n ≤ l.sum := by
  induction l with
  | nil => contradiction
  | cons x l ih =>
    rw [List.sum_cons]
    rcases List.mem_cons.mp h with rfl | hl
    · omega
    · have := ih hl
      omega

/-- Si la familia es imposible, debe excluir ambos sentidos de lectura. -/
theorem encuentros {m : Muestra} (hm : Correcta m) (rs : List Fila)
    (h : ¬ Admite (fun a d => (a,d) ∈ rs)) :
    (∃ r ∈ rs, numero r ∈ m.excepciones) ∧ (∃ r ∈ rs, numero (reflejo r) ∈ m.excepciones) := by
  have hc (i : Nat) (hi : 1 ≤ i) (hl : i ≤ 79) : color m i < 7 := by
    have r := hm.1 (i-1) (List.mem_range.mpr (by omega))
    rwa [show i-1+1 = i by omega] at r
  have uno : ∃ r ∈ rs, numero r ∈ m.excepciones := by
    apply Classical.byContradiction
    intro no
    apply h
    refine ⟨color m,hc,?_⟩
    intro a d ha hd hf hr
    exact (directa hm ha hd hf).resolve_right (fun he => no ⟨(a,d),hr,he⟩)
  have dos : ∃ r ∈ rs, numero (reflejo r) ∈ m.excepciones := by
    apply Classical.byContradiction
    intro no
    apply h
    refine ⟨fun i => color m (80-i), fun i hi hl => hc _ (by omega) (by omega),?_⟩
    intro a d ha hd hf hr
    let b := 80 - (a+3*d)
    have hb : 1 ≤ b := by unfold b; omega
    have hb' : b+3*d ≤ 79 := by unfold b; omega
    have ok := (directa hm hb hd hb').resolve_right (fun he => no ⟨(a,d),hr,he⟩)
    have hcol (i : Nat) (hi : 1 ≤ i) (hl : i ≤ 79) := List.mem_range.mpr (hc i hi hl)
    dsimp only
    rw [show 80-a = b+3*d by unfold b; omega,
        show 80-(a+d) = b+2*d by unfold b; omega,
        show 80-(a+2*d) = b+d by unfold b; omega]
    exact invertir _ (hcol _ (by omega) (by omega)) _ (hcol _ (by omega) (by omega))
      _ (hcol _ (by omega) (by omega)) _ (hcol _ (by omega) (by omega)) ok
  exact ⟨uno,dos⟩

theorem gasto {m : Muestra} (hm : Correcta m) (rs : List Fila)
    (h : ¬ Admite (fun a d => (a,d) ∈ rs)) :
    2*m.peso ≤ (rs.map (coste m)).sum := by
  have alcanza (g : Fila → Fila) (f : ∃ r ∈ rs, numero (g r) ∈ m.excepciones) :
      m.peso ≤ (rs.map (fun r => parte m (g r))).sum := by
    obtain ⟨r, hr, he⟩ := f
    have hp : m.peso ∈ rs.map (fun i => parte m (g i)) :=
      List.mem_map.mpr ⟨r,hr,by simp [parte,he]⟩
    exact cabe _ _ hp
  obtain ⟨uno,dos⟩ := encuentros hm rs h
  have u := alcanza id uno
  have v := alcanza reflejo dos
  change m.peso ≤ (rs.map (parte m)).sum at u
  rw [suma rs (coste m) (parte m) (fun r => parte m (reflejo r)) (fun _ => rfl)]
  omega

/-- Contar primero por palabra y después por fila. -/
theorem necesaria (ms : List Muestra) (rs : List Fila)
    (hc : ∀ m ∈ ms, Correcta m) (h : ¬ Admite (fun a d => (a,d) ∈ rs)) :
    2 * (ms.map Muestra.peso).sum ≤ (rs.map (carga ms)).sum := by
  induction ms with
  | nil => simp
  | cons m ms ih =>
    rw [List.forall_mem_cons] at hc
    have hi := ih hc.2
    have hg := gasto hc.1 rs h
    rw [suma rs (carga (m::ms)) (coste m) (carga ms) (by intro r; simp [carga]), List.map_cons, List.sum_cons]
    omega

abbrev Acotada (ms : List Muestra) (b : Nat) :=
  ∀ d ∈ List.range 27, d > 0 →
    (List.range (79-3*d)).all (fun i => decide (carga ms (i+1,d) ≤ b)) = true

theorem cota {ms : List Muestra} {b : Nat} (hb : Acotada ms b)
    (l : List Fila) (hv : ∀ r ∈ l, 1 ≤ r.1 ∧ 1 ≤ r.2 ∧ r.1+3*r.2 ≤ 79) :
      (l.map (carga ms)).sum ≤ l.length*b := by
    induction l with
    | nil => simp
    | cons r l ih =>
      rw [List.forall_mem_cons] at hv
      have salto := hb r.2 (List.mem_range.mpr (by omega)) hv.1.2.1
      have hh := of_decide_eq_true (List.all_eq_true.mp salto (r.1-1)
        (List.mem_range.mpr (by omega)))
      rw [show r.1-1+1=r.1 by omega] at hh
      change carga ms r ≤ b at hh
      have hi := ih hv.2
      rw [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul]
      omega

theorem garantia {ms : List Muestra} {b q : Nat}
    (hc : ∀ m ∈ ms, Correcta m) (hb : Acotada ms b)
    (hs : q*b < 2*(ms.map Muestra.peso).sum)
    (rs : List Fila) (hl : rs.length ≤ q)
    (hr : ∀ r ∈ rs, 1 ≤ r.1 ∧ 1 ≤ r.2 ∧ r.1+3*r.2 ≤ 79) :
    Admite (fun a d => (a,d) ∈ rs) := by
  apply Classical.byContradiction
  intro h
  have h₁ := necesaria ms rs hc h
  have h₂ := cota hb rs hr
  have h₃ := Nat.mul_le_mul_right b hl
  omega

end Erdos160.Pesos
