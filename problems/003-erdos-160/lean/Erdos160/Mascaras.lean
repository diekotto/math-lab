module

public import Erdos160.Grupos

@[expose] public section
namespace Erdos160.Mascaras

/-- En el bit i se guarda el bit k del color de la posición i+1. -/
def plano (w : Nat → Nat) (k : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => plano w k n ||| (((w (n+1)).testBit k).toNat <<< n)

theorem fuera (w : Nat → Nat) (k n i : Nat) (hi : n ≤ i) :
    (plano w k n).testBit i = false := by
  induction n with
  | zero => simp [plano]
  | succ n ih =>
    rw [plano, Nat.testBit_or, ih (by omega), Nat.testBit_shiftLeft]
    have lt : ((w (n+1)).testBit k).toNat < 2^(i-n) := by
      have := Nat.pow_le_pow_right (n := 2) (by decide) (by omega : 1 ≤ i-n)
      cases (w (n+1)).testBit k <;> simp <;> omega
    simp [Nat.testBit_lt_two_pow lt]

theorem leer (w : Nat → Nat) (k i n : Nat) (hi : i < n) :
    (plano w k n).testBit i = (w (i+1)).testBit k := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [plano, Nat.testBit_or, Nat.testBit_shiftLeft]
    by_cases h : i < n
    · simp [ih h, Nat.not_le.mpr h]
    · have e : i = n := by omega
      subst i
      rw [fuera _ _ _ _ (Nat.le_refl _)]
      cases (w (n+1)).testBit k <;> simp

def cambio (x h : Nat) : Nat := x ^^^ (x >>> h)

def dif (w : Nat → Nat) (h : Nat) : Nat :=
  cambio (plano w 0 79) h ||| cambio (plano w 1 79) h ||| cambio (plano w 2 79) h

theorem separa (w : Nat → Nat) {i h : Nat} (hi : i+h < 79)
    (ht : (dif w h).testBit i = true) : w (i+1) ≠ w (i+1+h) := by
  intro e
  have aux (k : Nat) : (cambio (plano w k 79) h).testBit i = false := by
    rw [cambio, Nat.testBit_xor, Nat.testBit_shiftRight, leer _ _ _ _ (by omega),
        leer _ _ _ _ (by omega), show h+i+1 = i+1+h by omega, e]
    simp
  simp [dif,aux] at ht

/-- El bit inicial de cada fila queda marcado al encontrar una terna de colores distintos. -/
def buenas (w : Nat → Nat) (h : Nat) : Nat :=
  let ab := dif w h
  let ac := dif w (2*h)
  let ad := dif w (3*h)
  let bc := ab >>> h
  let bd := ac >>> h
  let cd := ab >>> (2*h)
  (ab &&& ((ac &&& bc) ||| (ad &&& bd))) ||| (ac &&& ad &&& cd)

def cubierto (w : Nat → Nat) (h : Nat) : Bool :=
  buenas w h % 2^(79-3*h) == 2^(79-3*h)-1

theorem todas (w : Nat → Nat) {i h : Nat} (hi : i < 79-3*h)
    (ht : cubierto w h = true) :
    Grupos.tres (w (i+1)) (w (i+1+h)) (w (i+1+2*h)) (w (i+1+3*h)) = true := by
  have b := congrArg (fun x : Nat => x.testBit i) (beq_iff_eq.mp ht)
  simp only [Nat.testBit_mod_two_pow,Nat.testBit_two_pow_sub_one,decide_eq_true hi,
    Bool.true_and,buenas,Nat.testBit_and,Nat.testBit_or,Nat.testBit_shiftRight,
    Bool.or_eq_true,Bool.and_eq_true] at b
  have ab := separa w (i := i) (h := h) (by omega)
  have ac := separa w (i := i) (h := 2*h) (by omega)
  have ad := separa w (i := i) (h := 3*h) (by omega)
  have bc := separa w (i := h+i) (h := h) (by omega)
  have bd := separa w (i := h+i) (h := 2*h) (by omega)
  have cd := separa w (i := 2*h+i) (h := h) (by omega)
  rw [show h+i+1 = i+1+h by omega, show i+1+h+h = i+1+2*h by omega] at bc
  rw [show h+i+1 = i+1+h by omega, show i+1+h+2*h = i+1+3*h by omega] at bd
  rw [show 2*h+i+1 = i+1+2*h by omega, show i+1+2*h+h = i+1+3*h by omega] at cd
  simp [Grupos.tres]
  grind

/-- Si un paso deja bits sin cubrir, comprobar sus filas una a una. -/
abbrev Rapida (w : Nat → Nat) (ex : Nat → Nat → Prop) : Prop :=
  (∀ i ∈ List.range 79, w (i+1) < 7) ∧
  ∀ h ∈ List.range 27, h > 0 → cubierto w h = true ∨
    ∀ i ∈ List.range (79-3*h),
      let a := i+1
      Grupos.tres (w a) (w (a+h)) (w (a+2*h)) (w (a+3*h)) = true ∨ ex a h

theorem validacion {w : Nat → Nat} {ex : Nat → Nat → Prop} (v : Rapida w ex) :
    (∀ i ∈ List.range 79, w (i+1) < 7) ∧
    ∀ h ∈ List.range 27, h > 0 → ∀ i ∈ List.range (79-3*h),
      let a := i+1
      Grupos.tres (w a) (w (a+h)) (w (a+2*h)) (w (a+3*h)) = true ∨ ex a h := by
  refine ⟨v.1, ?_⟩
  intro h hm hp i hi
  rcases v.2 h hm hp with q | r
  · exact Or.inl (todas _ (List.mem_range.mp hi) q)
  · exact r i hi

#print axioms todas
#print axioms validacion
end Erdos160.Mascaras
