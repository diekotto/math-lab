import Erdos160.Clasificar
import Lean

namespace Erdos160.Literales
open Lean
private partial def number (s : ByteArray) (i n : Nat) : Nat :=
  if n ≤ 12 then Id.run do
    let mut x := 0
    for j in [i:i+n] do
      let c := (s.get! j).toNat
      x := (x <<< 4) + (if c ≤ 57 then c - 48 else c - 87)
    return x
  else
    let k := n/2
    (number s i (n-k) <<< (4*k)) ||| number s (i+(n-k)) k
elab "bits% " x:str : term => do
  let s := x.getString.toUTF8
  return mkRawNatLit (number s 0 s.size)
end Erdos160.Literales
