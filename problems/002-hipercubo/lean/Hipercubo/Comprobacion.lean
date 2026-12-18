import Hipercubo.Aristas

/-! Comprobación de las aristas de Q9 con el núcleo de Lean, sin `native_decide`. -/

namespace Hipercubo

/-- `x` tiene exactamente un bit encendido. -/
def unBit (x : Nat) : Bool := x != 0 && x &&& (x - 1) == 0

/-- Cada par es una arista de Q9 escrita como (menor, mayor). -/
def bienFormada (l : List (Nat × Nat)) : Bool :=
  l.all fun e => e.1 < e.2 && e.2 < 512 && unBit (e.1 ^^^ e.2)

/-- Orden lexicográfico estricto. Una lista creciente no repite aristas. -/
def creciente : List (Nat × Nat) → Bool
  | a :: b :: resto => (a.1 < b.1 || (a.1 == b.1 && a.2 < b.2)) && creciente (b :: resto)
  | _ => true

/-- Máscara de la dirección `i`: enciende el bit `u` por cada arista `(u, u + 2^i)` de la lista. -/
def mascaraDe (l : List (Nat × Nat)) (i : Nat) : Nat :=
  l.foldl (fun m e => if e.2 == e.1 + 2^i then m ||| 2^e.1 else m) 0

/-- ¿Está la arista entre `u` y `u + 2^i`? -/
def tiene (ms : List Nat) (u i : Nat) : Bool := (ms.getD i 0).testBit u

/-- Ningún cuadrado conserva sus cuatro lados. El cuadrado de base `u` y direcciones `i < j`,
con esos dos bits apagados en `u`, tiene vértices `u`, `u + 2^i`, `u + 2^j` y `u + 2^i + 2^j`. -/
def sinCuadrados (ms : List Nat) : Bool :=
  (List.range 9).all fun j => (List.range j).all fun i => (List.range 512).all fun u =>
    u.testBit i || u.testBit j ||
      !(tiene ms u i && tiene ms u j && tiene ms (u + 2^j) i && tiene ms (u + 2^i) j)

theorem longitud : aristas.length = 1532 := by decide +kernel
theorem formada : bienFormada aristas = true := by decide +kernel
theorem ordenada : creciente aristas = true := by decide +kernel
theorem coherentes : (List.range 9).map (mascaraDe aristas) = mascaras := by decide +kernel
theorem libre : sinCuadrados mascaras = true := by decide +kernel

theorem listaLibre : sinCuadrados ((List.range 9).map (mascaraDe aristas)) = true := by
  rw [coherentes, libre]

/-- El cuadrado de base 127 en las direcciones 7 y 8 llega al vértice 511. -/
theorem control : sinCuadrados ((List.range 9).map
    (mascaraDe [(127, 255), (127, 383), (255, 511), (383, 511)])) = false := by
  decide +kernel

#print axioms longitud
#print axioms formada
#print axioms ordenada
#print axioms coherentes
#print axioms libre
#print axioms listaLibre
#print axioms control

end Hipercubo
