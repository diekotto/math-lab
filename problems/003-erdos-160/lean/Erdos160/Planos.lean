module

public import Erdos160.Grupos

@[expose] public section

namespace Erdos160.Planos
set_option autoImplicit false

/-- Un plano por bit del color. La lista i comienza en el bit 80*i. -/
structure Bloque where
  a : Nat
  b : Nat
  c : Nat

/-- Un uno en el bit inicial de cada una de las k listas. -/
def unos (k : Nat) := ((1 <<< (80*k))-1) / ((1 <<< 80)-1)


private theorem geometrica (k : Nat) (s : Nat) (h : (2^80-1)*s = 2^(80*k)-1) :
    (2^80-1)*(1+2^80*s) = 2^(80*(k+1))-1 := by
  rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm, h, Nat.mul_add 80 k 1, Nat.mul_one,
      Nat.pow_add, Nat.mul_sub, Nat.mul_one, Nat.mul_comm (2^80)]
  have g := Nat.mul_le_mul_right (2^80) (show 1 ≤ 2^(80*k) from Nat.pow_pos (by decide))
  omega

private theorem div_unos (n : Nat) : unos n = (2^(80*n)-1)/(2^80-1) := by
  simp [unos, Nat.shiftLeft_eq]

theorem unos_succ (k : Nat) : unos (k+1) = 1+2^80*unos k := by
  have paso (l : Nat) (h : (2^80-1)*unos l = 2^(80*l)-1) :
      unos (l+1) = 1+2^80*unos l := by
    rw [div_unos (l+1)]
    exact (Nat.eq_div_of_mul_eq_right (by decide : 2^80-1 ≠ 0) (geometrica l _ h)).symm
  apply paso
  induction k with
  | zero => decide +kernel
  | succ k h => rw [paso k h]; exact geometrica k _ h

theorem bit_mascara {k i j m : Nat} (hi : i < k) (hj : j < m) (hm : m ≤ 80) :
    (unos k * ((1 <<< m)-1)).testBit (80*i+j) = true := by
  simp only [Nat.shiftLeft_eq, Nat.one_mul]
  induction k generalizing i with
  | zero => omega
  | succ k ih =>
    rw [unos_succ, Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
    have lt : 2^m - 1 < 2^80 := by
      have := Nat.pow_le_pow_right (n:=2) (by decide) hm
      have : 0 < 2^m := Nat.pow_pos (by decide)
      omega
    cases i with
    | zero =>
      rw [Nat.mul_zero, Nat.zero_add]
      have red (x : Nat) : x.testBit j = (x%2^80).testBit j := by
        rw [Nat.testBit_mod_two_pow, decide_eq_true (by omega : j<80), Bool.true_and]
      rw [red, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt lt, Nat.testBit_two_pow_sub_one]
      exact decide_eq_true hj
    | succ i =>
      rw [show 80*(i+1)+j = 80+(80*i+j) by omega, ← Nat.testBit_shiftRight,
          Nat.shiftRight_eq_div_pow, Nat.add_mul_div_left _ _ (by decide : 0<2^80),
          Nat.div_eq_of_lt lt, Nat.zero_add]
      exact ih (by omega)

theorem bit_unos {i k : Nat} (hi : i < k) : (unos k).testBit (80*i) = true := by
  simpa using bit_mascara hi (j := 0) (m := 1) (by decide) (by decide)

def lee (w : Bloque) (i : Nat) : Nat :=
  (w.a.testBit i).toNat + 2*(w.b.testBit i).toNat + 4*(w.c.testBit i).toNat

theorem ocho (w : Bloque) (i : Nat) : lee w i < 8 := by
  unfold lee
  cases w.a.testBit i <;> cases w.b.testBit i <;> cases w.c.testBit i <;> decide

def mueve (w : Bloque) (j : Nat) : Bloque := ⟨w.a >>> j,w.b >>> j,w.c >>> j⟩

@[simp] theorem lectura (w : Bloque) (j i : Nat) :
    lee (mueve w j) i = lee w (i+j) := by
  simp [lee, mueve, Nat.testBit_shiftRight, Nat.add_comm i j]

def dif (x y : Bloque) := (x.a ^^^ y.a) ||| (x.b ^^^ y.b) ||| (x.c ^^^ y.c)

private theorem bits (a b c d e f : Bool) :
    (xor a d || xor b e || xor c f) = true ↔
      a.toNat+2*b.toNat+4*c.toNat ≠ d.toNat+2*e.toNat+4*f.toNat := by
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

theorem distinto (x y : Bloque) (i : Nat) :
    (dif x y).testBit i = true ↔ lee x i ≠ lee y i := by
  simp only [dif, Nat.testBit_or, Nat.testBit_xor, lee]
  exact bits _ _ _ _ _ _

def fila (a b c d : Bloque) : Nat :=
  (dif a b &&& ((dif a c &&& dif b c) ||| (dif a d &&& dif b d))) |||
    (dif a c &&& dif a d &&& dif c d)

theorem sirve (a b c d : Bloque) (i : Nat) (h : (fila a b c d).testBit i = true) :
    3 ≤ [lee a i,lee b i,lee c i,lee d i].eraseDups.length := by
  have control : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, ∀ c ∈ List.range 8, ∀ d ∈ List.range 8,
      Grupos.tres a b c d = true → 3 ≤ [a,b,c,d].eraseDups.length := by decide +kernel
  apply control _ (List.mem_range.mpr (ocho _ _)) _ (List.mem_range.mpr (ocho _ _))
    _ (List.mem_range.mpr (ocho _ _)) _ (List.mem_range.mpr (ocho _ _))
  simp only [fila,Nat.testBit_and,Nat.testBit_or,Bool.or_eq_true,Bool.and_eq_true,distinto] at h
  simp [Grupos.tres]
  grind

/-- La máscara impide que una fila cruce al siguiente bloque de 80 bits. -/
def valida (w : Bloque) (n k : Nat) : Bool :=
  let u := unos k
  (List.range ((n-1)/3)).all fun i =>
    let d := i+1
    let mask := u*((1 <<< (n-3*d))-1)
    fila w (mueve w d) (mueve w (2*d)) (mueve w (3*d)) &&& mask == mask

def palabra (w : Bloque) (i j : Nat) := lee w (80*i+(j-1))

theorem colorea {w : Bloque} {n k i : Nat} (hn : n ≤ 79) (hi : i < k)
    (hw : valida w n k) : Colorea n 8 (palabra w i) := by
  refine ⟨fun _ _ _ => ocho _ _, ?_⟩
  intro a d ha hd hb
  have u := List.all_eq_true.mp hw (d-1) (List.mem_range.mpr (by omega))
  rw [Nat.sub_add_cancel hd,beq_iff_eq] at u
  have h := congrArg (fun x : Nat => x.testBit (80*i+(a-1))) u
  rw [Nat.testBit_and,bit_mascara hi (by omega) (by omega),Bool.and_true] at h
  have e := sirve _ _ _ _ _ h
  simp only [lectura, Nat.add_assoc, show a-1+d=a+d-1 by omega, show a-1+2*d=a+2*d-1 by omega,
    show a-1+3*d=a+3*d-1 by omega] at e
  exact e

def coincide (w p : Bloque) (m k l d : Nat) : Bool :=
  (List.range m).all fun j => dif (mueve w (l+j*d)) (mueve p j) &&& unos k == 0

def patron (p : Bloque) (i j : Nat) := lee p (80*i+j)

theorem conserva {w p : Bloque} {m k l d i : Nat} (hi : i < k) (hc : coincide w p m k l d)
    {j : Nat} (hj : j < m) : palabra w i (l+1+j*d) = patron p i j := by
  have h := congrArg (fun x : Nat => x.testBit (80*i))
    (beq_iff_eq.mp (List.all_eq_true.mp hc j (List.mem_range.mpr hj)))
  rw [Nat.testBit_and, bit_unos hi, Bool.and_true, Nat.zero_testBit] at h
  have t := (not_congr (distinto (mueve w (l+j*d)) (mueve p j) (80*i))).mp (by simp [h])
  simpa [palabra, patron, show l+1+j*d-1=l+j*d by omega] using t

#print axioms colorea
#print axioms conserva
end Erdos160.Planos
