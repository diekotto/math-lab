module

public import Erdos160.Problema

@[expose] public section
namespace Erdos160.Ciclos

private theorem sinDuplicados (l : List Nat) : l.eraseDups.Nodup := by
  cases l with
  | nil => simp
  | cons a t =>
    rw [List.eraseDups_cons, List.nodup_cons]
    refine ⟨?_, sinDuplicados _⟩
    simp [List.mem_eraseDups]
termination_by l.length
decreasing_by exact Nat.lt_succ_of_le (List.length_filter_le _ _)

private theorem orden (x y z t : Nat) :
    [x,y,z,t].eraseDups.length ≤ [t,z,y,x].eraseDups.length := by
  apply (sinDuplicados [x,y,z,t]).length_le_of_subset
  intro u hu
  simp [List.mem_eraseDups] at hu ⊢
  grind

/-- Se toman todos los pasos no nulos, incluidos los no invertibles. -/
def Circular (p k : Nat) (c : Nat → Nat) : Prop :=
  (∀ i, i < p → c i < k) ∧
  ∀ a d, a < p → 0 < d → d < p →
    3 ≤ [c (a%p), c ((a+d)%p), c ((a+2*d)%p), c ((a+3*d)%p)].eraseDups.length

def repetir (p : Nat) (c : Nat → Nat) (i : Nat) := c ((i-1)%p)

theorem tresCopias {p k : Nat} {c : Nat → Nat} (hp : 0 < p) (h : Circular p k c) :
    Colorea (3*p) k (repetir p c) := by
  constructor
  · intro i _ _
    exact h.1 _ (Nat.mod_lt _ hp)
  · intro a d ha hd hf
    have r := h.2 ((a-1)%p) d (Nat.mod_lt _ hp) hd (by omega)
    simp only [Nat.mod_mod, Nat.mod_add_mod] at r
    simp only [repetir, show a+d-1 = a-1+d by omega, show a+2*d-1 = a-1+2*d by omega,
      show a+3*d-1 = a-1+3*d by omega]
    exact r

theorem dosCopias {p k : Nat} {c : Nat → Nat} (hp : 0 < p) :
    Circular p k c ↔ Colorea (2*p) k (repetir p c) := by
  constructor
  · intro h
    have h₃ := tresCopias hp h
    exact ⟨fun i a b => h₃.1 i a (by omega), fun i d a b t => h₃.2 i d a b (by omega)⟩
  intro h
  constructor
  · intro i hi
    have r := h.1 (i+1) (by omega) (by omega)
    simpa [repetir, Nat.mod_eq_of_lt hi] using r
  · have fila (x y : Nat) (hy : 0 < y) (hf : x + 3*y < 2*p) :
        3 ≤ [c (x%p), c ((x+y)%p), c ((x+2*y)%p), c ((x+3*y)%p)].eraseDups.length := by
      have r := h.2 (x+1) y (by omega) hy (by omega)
      simpa only [repetir, Nat.add_sub_cancel, show x+1+y-1=x+y by omega,
        show x+1+2*y-1=x+2*y by omega, show x+1+3*y-1=x+3*y by omega] using r
    intro a d ha hd hd'
    by_cases cabe : a+3*d < 2*p
    · exact fila a d hd cabe
    let b := a+3*d-2*p
    let e := p-d
    have h₀ : a+3*d = b+2*p := by dsimp [b]; omega
    have h₁ : a+2*d = b+e+p := by dsimp [b,e]; omega
    have h₂ : b+2*e = a+d := by dsimp [b,e]; omega
    have h₃ : b+3*e = a+p := by dsimp [b,e]; omega
    have r := fila b e (by dsimp [e]; omega) (by omega)
    rw [h₂, h₃, Nat.add_mod_right] at r
    rw [h₀, h₁, Nat.add_mul_mod_self_right, Nat.add_mod_right]
    exact Nat.le_trans r (orden _ _ _ _)

def Doble (n p : Nat) (c : Nat → Nat) : Prop :=
  ∃ a, 1 ≤ a ∧ a+2*p ≤ n+1 ∧ ∀ i, i < p → c (a+i) = c (a+p+i)

theorem desdeDoble {n p k : Nat} {c : Nat → Nat} (hp : 0 < p)
    (h : Colorea n k c) (hs : Doble n p c) : ∃ f, Circular p k f := by
  obtain ⟨a, ha, hf, he⟩ := hs
  let f := fun i => c (a+i)
  have lee (i : Nat) (hi : 1 ≤ i) (h₁ : i ≤ 2*p) :
      repetir p f i = c (a+i-1) := by
    change c (a+(i-1)%p) = _
    by_cases h₂ : i ≤ p
    · rw [Nat.mod_eq_of_lt (by omega : i-1 < p), show a+(i-1) = a+i-1 by omega]
    have ht : i-1 = i-1-p+p := by omega
    rw [ht, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega : i-1-p < p),
      he (i-1-p) (by omega), show a+p+(i-1-p) = a+i-1 by omega]
  refine ⟨f, (dosCopias hp).mpr ⟨?_, ?_⟩⟩
  · intro i hi h₁
    rw [lee i hi h₁]
    exact h.1 _ (by omega) (by omega)
  · intro i d hi hd h₁
    rw [lee i hi (by omega), lee (i+d) (by omega) (by omega),
      lee (i+2*d) (by omega) (by omega), lee (i+3*d) (by omega) (by omega),
      show a+(i+d)-1 = a+i-1+d by omega, show a+(i+2*d)-1 = a+i-1+2*d by omega,
      show a+(i+3*d)-1 = a+i-1+3*d by omega]
    exact h.2 _ _ (by omega) hd (by omega)

theorem imposiblePar {q k : Nat} {c : Nat → Nat} (hq : 0 < q) :
    ¬ Circular (2*q) k c := by
  intro h
  have r := h.2 0 q (by omega) hq (by omega)
  simp only [Nat.zero_add, show 3*q = q+2*q by omega, Nat.add_mod_right,
    Nat.mod_self, Nat.zero_mod] at r
  have dos (a b : Nat) : [a,b,a,b].eraseDups.length < 3 := by
    simp [List.eraseDups, List.eraseDupsBy, List.eraseDupsBy.loop]
    cases h₁ : b == a <;> simp
  exact Nat.not_lt_of_ge r (dos _ _)

def ciclo23 : List Nat := [0,0,1,2,0,1,2,3,4,5,1,5,6,1,4,2,5,2,6,6,3,4,3]

def testigo : Nat → List Nat
  | 1 => [0]
  | 3 => [0,1,2]
  | 5 => [0,0,1,2,3]
  | 7 => [0,0,1,2,1,3,2]
  | 9 => [0,0,1,2,1,3,4,2,5]
  | 11 => [0,0,1,2,1,3,2,3,4,4,5]
  | 13 => [0,0,1,2,0,1,2,3,4,3,5,5,6]
  | 15 => [0,0,1,2,0,1,3,2,4,5,4,6,5,6,3]
  | 17 => [0,0,1,2,0,0,3,1,3,4,2,5,4,5,3,6,3]
  | 19 => [0,0,1,2,0,0,3,1,1,2,4,2,5,3,5,6,3,4,6]
  | 21 => [0,0,1,2,0,2,3,1,1,4,5,6,5,2,4,6,6,3,4,3,5]
  | 23 => ciclo23
  | _ => []

theorem pequenos {p : Nat} (hp : p ≤ 23) (impar : p%2 = 1) :
    Circular p 7 (fun i => (testigo p)[i]!) := by
  have cert : ∀ q ∈ List.range 24, q%2 = 1 →
      (testigo q).length = q ∧ (∀ i ∈ List.range q, (testigo q)[i]! < 7) ∧
      ∀ a ∈ List.range q, ∀ d ∈ List.range q, 0 < d →
        3 ≤ [(testigo q)[a%q]!, (testigo q)[(a+d)%q]!, (testigo q)[(a+2*d)%q]!,
          (testigo q)[(a+3*d)%q]!].eraseDups.length := by decide +kernel
  obtain ⟨_, paleta, filas⟩ := cert p (List.mem_range.mpr (by omega)) impar
  exact ⟨fun i hi => paleta i (List.mem_range.mpr hi), fun a d ha hd hl =>
    filas a (List.mem_range.mpr ha) d (List.mem_range.mpr hl) hd⟩

theorem existe23 : Circular 23 7 (fun i => ciclo23[i]!) :=
  pequenos (p:=23) (by decide) (by decide)

def lista72 : List Nat := (List.range 72).map fun i =>
  (3165200121365332434624501652001213653324346245016520012136530243462631 / 10^(71-i)) % 10

theorem ejemplo72 : Colorea 72 7 (pintar lista72) ∧ Doble 72 23 (pintar lista72) := by
  refine ⟨desdeLista (by decide +kernel), 4, by decide, by decide, ?_⟩
  have h : ∀ i ∈ List.range 23, pintar lista72 (4+i) = pintar lista72 (4+23+i) := by
    decide +kernel
  exact fun i hi => h i (List.mem_range.mpr hi)

/-- Las dos premisas que se contrastan por enumeración fuera de Lean. -/
def ExclusionCircular : Prop :=
  ∀ p, 25 ≤ p → p ≤ 79 → p%2 = 1 → ∀ f, ¬ Circular p 7 f

def Exclusion73 : Prop :=
  ∀ p, 9 ≤ p → p ≤ 23 → p%2 = 1 → ∀ w, Colorea 73 7 w →
    ∀ a, 1 ≤ a → a+p ≤ 37 → ¬ ∀ i, i < p → w (a+i) = w (a+p+i)

theorem maximoCircular (h : ExclusionCircular) {p : Nat} {f : Nat → Nat}
    (hp : 0 < p) (h₁ : p ≤ 79) (h₂ : Circular p 7 f) : p%2 = 1 ∧ p ≤ 23 := by
  have impar : p%2 = 1 := by
    apply Classical.byContradiction
    intro par
    have dos : p = 2*(p/2) := by omega
    exact imposiblePar (q:=p/2) (c:=f) (k:=7) (by omega) (dos ▸ h₂)
  exact ⟨impar, Classical.byContradiction fun ht => h p (by omega) h₁ impar f h₂⟩

theorem clasificacionCircular (h : ExclusionCircular) {p : Nat} (hp : 0 < p) (h₁ : p ≤ 79) :
    (∃ f, Circular p 7 f) ↔ p%2 = 1 ∧ p ≤ 23 := by
  constructor
  · rintro ⟨f, hf⟩
    exact maximoCircular h hp h₁ hf
  · rintro ⟨impar, corto⟩
    exact ⟨_, pequenos corto impar⟩

private theorem reflejar73 {w : Nat → Nat} (h : Colorea 73 7 w) :
    Colorea 73 7 (fun i => w (74-i)) := by
  refine ⟨fun i a b => h.1 _ (by omega) (by omega), ?_⟩
  intro i d hi hd ht
  have r := h.2 (74-(i+3*d)) d (by omega) hd (by omega)
  rw [show 74-(i+3*d)+d = 74-(i+2*d) by omega,
    show 74-(i+3*d)+2*d = 74-(i+d) by omega, show 74-(i+3*d)+3*d = 74-i by omega] at r
  exact Nat.le_trans r (orden _ _ _ _)

theorem maximoDoble (hc : ExclusionCircular) (he : Exclusion73)
    {n p : Nat} {c : Nat → Nat} (hp : 8 ≤ p) (hp' : p ≤ 79)
    (h : Colorea n 7 c) (hs : Doble n p c) : n ≤ 72 := by
  obtain ⟨f, hf⟩ := desdeDoble (by omega : 0 < p) h hs
  obtain ⟨impar, corto⟩ := maximoCircular hc (by omega) hp' hf
  apply Classical.byContradiction
  intro hn
  obtain ⟨a, ha, ht, eq⟩ := hs
  let b := min (a-1) (n-73)
  have hb : b ≤ n-73 ∧ b < a ∧ a+2*p ≤ b+74 := by dsimp [b]; omega
  let w := fun i => c (b+i)
  have h₇₃ : Colorea 73 7 w := by
    refine ⟨fun i hi h₁ => h.1 (b+i) (by omega) (by omega), ?_⟩
    intro i d hi hd h₁
    simpa only [w, Nat.add_assoc] using h.2 (b+i) d (by omega) hd (by omega)
  by_cases lado : a-b+p ≤ 37
  · apply he p (by omega) corto impar w h₇₃ (a-b) (by omega) lado
    intro i hi
    change c (b+(a-b+i)) = c (b+(a-b+p+i))
    rw [show b+(a-b+i) = a+i by omega, show b+(a-b+p+i) = a+p+i by omega]
    exact eq i hi
  · let v := 75-(a-b)-2*p
    apply he p (by omega) corto impar _ (reflejar73 h₇₃) v (by dsimp [v]; omega)
      (by dsimp [v]; omega)
    intro i hi
    change c (b+(74-(v+i))) = c (b+(74-(v+p+i)))
    rw [show b+(74-(v+i)) = a+p+(p-1-i) by dsimp [v]; omega,
        show b+(74-(v+p+i)) = a+(p-1-i) by dsimp [v]; omega]
    exact (eq (p-1-i) (by omega)).symm

#print axioms tresCopias
#print axioms dosCopias
#print axioms desdeDoble
#print axioms imposiblePar
#print axioms pequenos
#print axioms existe23
#print axioms ejemplo72
#print axioms maximoCircular
#print axioms clasificacionCircular
#print axioms maximoDoble

end Erdos160.Ciclos
