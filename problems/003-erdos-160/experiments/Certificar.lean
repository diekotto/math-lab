import Erdos160.Veinte
import Std.Tactic.BVDecide.LRAT.Parser

open Std.Tactic.BVDecide Erdos160.Prescripcion.Veinte

def main (args : List String) : IO Unit := do
  let n :: resto := args | throw (.userError "Falta la longitud")
  let f ← match n with
    | "78" => pure instancia
    | "75" => pure segunda
    | _ => throw (.userError "Las longitudes válidas son 75 y 78")
  match resto with
  | [] => IO.print f.dimacs
  | [ruta] =>
    let pasos ← LRAT.loadLRATProof ruta
    unless LRAT.check pasos f do throw (.userError "Certificado LRAT rechazado")
    IO.println s!"Certificado aceptado. {f.clauses.size} cláusulas, {pasos.size} pasos LRAT."
  | _ => throw (.userError "Se espera la ruta de un certificado o ningún argumento")
