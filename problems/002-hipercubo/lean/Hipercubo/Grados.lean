import Std

/-! Tablas y cierre de proofs/grados.md. La cuenta de incidencias,
    la reducción del anexo y el descarte de la igualdad se hacen en el texto. -/

namespace Hipercubo.Grados

private def rango (a b : Nat) : List Nat :=
  (List.range (b+1-a)).map (· + a)

/-- Las dos esquinas unidas por un lado j. Elimina los denominadores con 8xyj. -/
def grandes : Bool :=
  (rango 4 8).all fun t => (rango 1 t).all fun j =>
  (rango (t+1) 9).all fun x => (rango (j+1) 9).all fun y =>
    8*x*y*j*(x+y) + 5*t*x*y*j <
      8*x*y*j*(j+6) + 6*(t+j)*((x-3)*(x-2)*y + (y-3)*(y-2)*x)

private def unidad : Nat := 6480

private def esquina (r i j : Nat) : Nat :=
  (r-3)*(r-2)*(i+j)*unidad / (3*r*i*j)

private def fila (t a b c x y z u : Nat) : Bool :=
  let cuatro := decide (x = 4 ∧ y = 4 ∧ z = 3 ∧ u = 3)
  let h := 12+t+a+b+c - (x+y+z+u+min a (min b c))
  let coste := esquina x t a + esquina y t c + esquina z c b + esquina u b a
  let general := coste + 4*h*unidad / (9*t)
  let reserva := coste + unidad/2 + 4*(h-3)*unidad / (9*max a (max b c))
  let excepciones := match t with
    | 1 => [x,y,z,u].all (fun r => r == 3 || r == 4) && x+y+z+u == 15
    | 2 => a == 1 && b == 1 && c == 1 &&
        ((x ≤ 4 && y ≤ 4 && z == 3 && u == 3) ||
          (x == 3 && y == 3 && z ≥ 3 && u ≥ 3 && z+u == 7))
    | _ => a == 1 && b == 1 && ((cuatro && c ≤ 2) ||
          (c == 2 && x == 4 && y == 5 && z == 3 && u == 3))
  (general ≤ unidad) == excepciones &&
    (!(t == 3 && x == 4 && y == 4) ||
      (((9*reserva < 10*unidad) == (cuatro && a == 1 && b == 1 && c ≤ 2)) &&
      (a != 1 || c != 1 || (cuatro && b == 1) || 7*unidad ≤ 6*reserva)))

def pequenas : Bool :=
  (rango 1 3).all fun t => (rango 1 t).all fun c => (rango 1 c).all fun a =>
  (rango 1 t).all fun b => (rango (t+1) 5).all fun x => (rango (t+1) 5).all fun y =>
  (rango (max b c+1) 5).all fun z => (rango (max a b+1) 5).all fun u =>
    fila t a b c x y z u

theorem tablaGrande : grandes = true := by decide +kernel
theorem tablasPequenas : pequenas = true := by decide +kernel

/-- U, V, Z y O son los recuentos del apartado 1. -/
theorem cota {m u v z o : Int} (suma : 2*u = v+2*(1536-m))
    (cuadrados : u = 4*(1536-m)+z-o) (reparto : 3*z < 3*o+2*u) :
    v ≤ 22*(1536-m)-2 := by omega

#print axioms tablaGrande
#print axioms tablasPequenas
#print axioms cota

end Hipercubo.Grados
