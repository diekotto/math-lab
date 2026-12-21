module

public import Erdos11.Cola26
public import Erdos11.Comparador

@[expose] public section
namespace Erdos11
open Std Lean.Grind OrderedRing

def listaB : List Nat := [1,3,5,8,10,12,16,19,20,24,27,32,34,35,38,41,42,43,44,46,48,49,51,53,57,60]

-- m es un residuo ficticio para los resultados que no eliminan ninguna etiqueta.
def histograma7 (n : Nat) (a : List Nat) : List Nat :=
  let v := a.map (2^·)
  let cero := List.replicate (n+1) 0
  let suma (x y : List Nat) := x.zipWith (· + ·) y
  let residuos (m : Nat) :=
    let rs := (v.map (·%m)).eraseDups
    (m, m-rs.length) :: rs.map (·, 1)
  (residuos 9).foldl (fun h (i,r) =>
    let x := v.filter fun t => t%9 != i
    suma h ((residuos 25).foldl (fun g (j,s) =>
      let y := x.filter fun t => t%25 != j
      suma g ((residuos 49).foldl (fun l (k,u) =>
        let m := y.countP fun t => t%49 != k
        l.modify (n-m) (·+r*s*u)) cero)) cero)) cero

def histograma26 := histograma7 26

set_option maxHeartbeats 1500000 in
theorem datosB : listaB.length = 26 ∧ listaB.Pairwise (· < ·) ∧
    ((listaB.all fun x => 0 < x && x ≤ 60) = true) ∧
    histograma26 listaB = [420,1452,1233,504,1051,2346,2691,1106,216,6] ++ List.replicate 17 0 := by
  decide +kernel

theorem separaB {p : Nat} (hp : Primo p) (grande : 11 ≤ p) {x y : Nat}
    (hx : x ∈ listaB) (hy : y ∈ listaB) (e : 2^x % p^2 = 2^y % p^2) : x = y := by
  have cop : Nat.gcd 2 (p^2) = 1 := by
    apply Nat.gcd_pow_right_of_gcd_eq_one
    exact Nat.gcd_eq_one_iff.mpr fun d a b => (hp.2 d b).resolve_right (fun eq =>
      Nat.not_dvd_of_pos_of_lt (by decide : 0 < 2) (by omega : 2 < p) (eq ▸ a))
  have aux {a b : Nat} (ha : a ∈ listaB) (hb : b ∈ listaB) (lt : a < b)
      (eq : 2^a % p^2 = 2^b % p^2) : False := by
    have low := List.all_eq_true.mp datosB.2.2.1 a ha
    have high := List.all_eq_true.mp datosB.2.2.1 b hb
    simp only [Bool.and_eq_true, decide_eq_true_eq] at low high
    have r := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq eq.symm)
    have dif : 2^b - 2^a = 2^a * (2^(b-a)-1) := by
      rw [Nat.mul_sub, ← Nat.pow_add, Nat.add_sub_of_le (Nat.le_of_lt lt), Nat.mul_one]
    rw [dif, ← Nat.dvd_gcd_mul_iff_dvd_mul, Nat.gcd_comm,
        Nat.gcd_pow_left_of_gcd_eq_one cop, Nat.one_mul] at r
    exact cola26 hp grande (by omega : 0 < b-a) (by omega) r
  rcases Nat.lt_trichotomy x y with lt|eq|lt
  · exact (aux hx hy lt e).elim
  · exact eq
  · exact (aux hy hx lt e.symm).elim

section
variable {K : Type} [CommRing K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K]
    [OrderedRing K]

def costeB (F : Nat → K) :=
  ponderada F 17 [6, 216, 1106, 2691, 2346, 1051, 504, 1233, 1452, 420]

/-- Las tres barreras corresponden a una terna de diez, ocho de nueve
    o siete de nueve acompañadas de al menos ochenta de ocho. -/
theorem descarte26 (F : Nat → K) (pos : 0 < F 18)
    (paso : 140 * F 17 < F 16) (cota : ∀ i, 17 ≤ i → i < 26 → 149 * F (i+1) ≤ F i) :
    costeB F < 6 * F 17 + 224 * F 18 ∧ costeB F < F 16 ∧
    costeB F < 8 * F 17 ∧ costeB F < 7 * F 17 + 80 * F 18 := by
  have h17 := cota 17 (by decide) (by decide)
  have h18 := cota 18 (by decide) (by decide)
  have h19 := cota 19 (by decide) (by decide)
  have h20 := cota 20 (by decide) (by decide)
  have h21 := cota 21 (by decide) (by decide)
  have h22 := cota 22 (by decide) (by decide)
  have h23 := cota 23 (by decide) (by decide)
  have h24 := cota 24 (by decide) (by decide)
  have h25 := cota 25 (by decide) (by decide)
  simp only [costeB, ponderada]
  grind

end

/-- Al quitar por turnos las tres celdas, un bloque aporta al menos su exceso. -/
theorem exceso26 (x y z : Nat) :
    x+y+z-1 ≤ (y+z-1) + (x+z-1) + (x+y-1) := by omega

/-- Descartar siete ternas de nueve usando solo dos de las celdas de cinco.
    p, q y s suman las parejas de las dos familias y sus cruces simples. -/
theorem ocho26 {p q s d h : Nat} (hp : 2 ≤ p) (hq : 4 ≤ q) (hs : s ≤ p+q)
    (hd : d ≤ 7) (h8 : 19*(p+q) ≤ h+s+4*d) : 80 ≤ h := by omega

/-- Sin dos cincos en una columna, a y b son sus recuentos por fila y r el
    tamaño de la primera. El último sumando recoge la pareja Q compartida. -/
theorem filas26 {a b r h : Nat} (dos : 2 ≤ a+b) (tres : a+b ≤ 3) (ord : b ≤ a)
    (sup : r ≤ 12+a) (inf : 26 ≤ r+12+b) (tope : h ≤ 6)
    (cota : a*(16-r) + b*(r-10) + (if a = 3 then 5 else 0) +
      (if a = b then 1 else 0) ≤ h) :
    a = 2 ∧ b = 0 ∧ r = 14 := by
  have casos : (a = 1 ∧ b = 1) ∨ (a = 2 ∧ b = 0) ∨ (a = 2 ∧ b = 1) ∨
      (a = 3 ∧ b = 0) := by omega
  rcases casos with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩ <;> simp_all <;> omega

/-- Hay doce cruces de las dos P comunes con Q exteriores. Una coincidencia
    en la tercera columna puede descontarse dos veces. -/
theorem seis26 {c u d h : Nat} (extremos : c+u ≤ 4) (tercera : u ≤ 2)
    (cruces : 12 ≤ c+2*u+d) (h9 : d ≤ h) (tope : h ≤ 6) :
    h = 6 ∧ d = 6 ∧ c = 2 ∧ u = 2 := by omega

/-- Dos parejas de la columna de cada cinco. t etiquetas en las parejas P
    inferiores, b parejas internas arriba y e abajo. -/
theorem columna26 {t b e : Int} (ht : 0 ≤ t) (le : t ≤ 2) (hb : 0 ≤ b) (he : 0 ≤ e)
    (caben : t ≤ 2-b+e) : t*b ≤ b+e := by
  have : t = 0 ∨ t = 1 ∨ t = 2 := by omega
  rcases this with h|h|h <;> rw [h] <;> omega

-- Sumas de p, q, pq y cruces simples sobre r interiores con n etiquetas externas.
def interior26 (r n p q pq s : Int) : Nat → Int
  | 0 => 1225*r
  | 1 => 73*n*r
  | 2 => n*(n-1)*r + 47*p + 23*q
  | 3 => (n-2)*(p+q)-s
  | 4 => pq-s
  | _ => 0

-- Coeficiente de grado j tras multiplicar por (1+x)^d.
def eleva26 (v : Nat → Int) : Nat → Nat → Int
  | 0, j => v j
  | _+1, 0 => v 0
  | d+1, j+1 => eleva26 v d j + eleva26 v d (j+1)

/-- b, e, l, s, z son los parámetros de las cuatro celdas de tamaño cuatro
    y de las dos columnas con cinco de la prueba escrita. -/
def momento26 (b e l s z : Int) (j : Nat) :=
  interior26 3 26 18 15 90 (3*(4+l)) j +
    eleva26 (interior26 4 22 20 (15+b) (76+6*b-z) s) 4 j +
    eleva26 (interior26 2 21 4 (6+e) (12+2*e) (6+2*e)) 5 j

theorem final26 {b e l s z : Int} (hb : 0 ≤ b) (he : 0 ≤ e) (hl : l ≤ 4+b-e)
    (hs : s ≤ 8+3*l+2*b) (hz : z ≤ b+e) :
    (∀ j < 10, momento26 0 0 4 20 0 j ≤ momento26 b e l s z j) ∧
    ((∀ j < 10, momento26 0 0 4 20 0 j = momento26 b e l s z j) →
      b = 0 ∧ e = 0 ∧ l = 4 ∧ s = 20 ∧ z = 0) := by
  constructor
  · intro j hj
    have : j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 ∨ j = 7 ∨
        j = 8 ∨ j = 9 := by omega
    rcases this with h|h|h|h|h|h|h|h|h|h <;> subst j <;>
      simp only [momento26, eleva26, interior26] <;> omega
  · intro h
    have h2 := h 2 (by decide)
    have h3 := h 3 (by decide)
    have h4 := h 4 (by decide)
    simp only [momento26, eleva26, interior26] at h2 h3 h4
    omega

#print axioms datosB
#print axioms separaB
#print axioms descarte26
#print axioms exceso26
#print axioms ocho26
#print axioms filas26
#print axioms seis26
#print axioms columna26
#print axioms final26
end Erdos11
