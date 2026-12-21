module

@[expose] public section
namespace Erdos155

def todas (base : Nat) (p : Nat → Bool) : Nat → Bool
  | 0 => true
  | i+1 => p (base+i) && todas base p i

/-- El bit d−x de rev registra la marca x. Tras desplazar, el bit z−x
    registra la distancia a la marca nueva z. -/
def descarta (d usadas rev fin : Nat) (f : Nat → Bool) : Nat → Bool
  | 0 => f usadas
  | i+1 => todas (fin+1) (fun z =>
    let nuevas := rev >>> (d-z)
    if nuevas &&& usadas == 0 then
      descarta d (usadas ||| nuevas) (rev ||| (1 <<< (d-z))) z f i
    else true) (d-fin-i)

def inicio (d x : Nat) := (1 <<< d) ||| (1 <<< (d-x))

def excluye (r d : Nat) :=
  descarta d 6 (inicio d 1) 1
    (fun s => descarta d s (inicio d 2) 2 (fun _ => false) (r-1)) (r-1)

theorem cuatro : excluye 3 13 = true := by decide +kernel

-- Cada par de marcas iniciales se verifica aparte para limitar la memoria.
set_option Elab.async false in
set_option maxHeartbeats 60000000 in
set_option maxRecDepth 10000 in
theorem seis : excluye 5 36 = true := by
  unfold excluye
  rw [descarta]
  change todas 2 _ 32 = true
  repeat
    rw [todas,Bool.and_eq_true]
    constructor
    · dsimp only [Nat.reduceAdd, Nat.reduceSub]
      first
      | rw [ite_eq_right (by decide)]
      | rw [ite_eq_left (by decide),descarta]
        simp only [Nat.reduceSub,Nat.reduceAdd]
        repeat
          rw [todas,Bool.and_eq_true]
          constructor
          · as_aux_lemma => decide +kernel
        rfl
  rfl

end Erdos155
