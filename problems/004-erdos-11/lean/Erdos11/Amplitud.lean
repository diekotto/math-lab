module

public import Erdos11.Optimo26

@[expose] public section
namespace Erdos11

def corta25 : List Nat :=
  [1,2,4,6,8,12,14,20,21,28,29,30,31,34,35,36,37,38,39,40,43,45,47,53,63]

def corta26 : List Nat :=
  [1,3,4,6,8,14,15,16,17,18,19,20,23,25,28,29,30,31,32,33,34,40,42,44,45,47]

set_option maxHeartbeats 1500000 in
theorem datosCorta25 : corta25.length = 25 ∧ corta25.Pairwise (· < ·) ∧
    corta25.head? = some 1 ∧ corta25.getLast? = some 63 ∧
    histograma7 25 corta25 = [420,1554,1224,435,1226,2986,2282,792,106] ++ List.replicate 17 0 := by
  decide +kernel

set_option maxHeartbeats 1500000 in
theorem datosCorta26 : corta26.length = 26 ∧ corta26.Pairwise (· < ·) ∧
    corta26.head? = some 1 ∧ corta26.getLast? = some 47 ∧
    histograma26 corta26 = histograma26 listaB := by
  rw [datosB.2.2.2]
  decide +kernel

/-- Dos parejas de la misma paridad en Q, unidas por dos parejas P. -/
theorem rectangulo25 (a b c d : Int) (hab : a < b) (hcd : c < d) (dist : a ≠ c)
    (q : 42 ∣ b-a) (r : 42 ∣ d-c)
    (p : (20 ∣ c-a ∧ 20 ∣ d-b) ∨ (20 ∣ d-a ∧ 20 ∣ c-b)) :
    62 ≤ b-a ∨ 62 ≤ d-c ∨ 62 ≤ d-a ∨ 62 ≤ b-c := by
  omega

/-- Se usa en las dos cadenas que empiezan en 6 y 12. -/
def Cadena (f : Nat → Nat) (i : Nat) :=
  f (i+1) + f (i+21) ≤ 1 ∧ f (i+2) + f (i+22) ≤ 1 ∧
  f (i+3) + f (i+23) ≤ 1 ∧ 1 ≤ f i + f (i+21) ∧
  1 ≤ f (i+1) + f (i+22) ∧ 1 ≤ f (i+2) + f (i+23) ∧
  1 ≤ f (i+3) + f (i+24)

theorem pasoCadena26 {f : Nat → Nat} {i : Nat} (h : Cadena f i) :
    1 ≤ f i + f (i+24) := by
  unfold Cadena at h
  omega

/-- Residuos necesarios en el intervalo [-1,45] con U empezando en 0. -/
theorem amplitud26 (f : Nat → Nat) (a : f 0 = 1) (b : f 42 = 1)
    (seis : Cadena f 6) (doce : Cadena f 12)
    (q18 : 1 ≤ f 18 + f 39) (q19 : 1 ≤ f 19 + f 40)
    (p19 : f 19 + f 39 ≤ 1) (mixta : f 40 ≤ f 19) :
    5 ≤ f 0 + f 6 + f 12 + f 18 + f 24 + f 30 + f 36 + f 42 := by
  have h : 1 ≤ f 6 + f 30 := pasoCadena26 seis
  have j : 1 ≤ f 12 + f 36 := pasoCadena26 doce
  omega

#print axioms datosCorta25
#print axioms datosCorta26
#print axioms rectangulo25
#print axioms pasoCadena26
#print axioms amplitud26

end Erdos11
