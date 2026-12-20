module

public import Erdos160.Reflexion

@[expose] public section
namespace Erdos160

/-- Palabras decimales de 74 posiciones, incluidos los ceros iniciales implícitos. -/
def dos74 : List Nat :=
  [52310363002140151654221346620536533100244564501663421135625203210046402415,
   62310363002140151654221346620536533100244564501663421135625203210046402416,
   11065031532342210546260413441635503100240554623342306163502113414524056022,
   16065031532342210546260413441635503100240554623342306163502113414524056062,
   31140556114620520065243463354316015100252062435446343156001501632265503224,
   51140556114620520065243463354316015100252062435446343156001501632265503225,
   61140556114620520065243463354316015100252062435446343156001501632265503226,
   24011505204363511245262464302336105012050264410436316153122546430150522031,
   24611505204363511245262464302336105012050264410436316153122546430150522631,
   5066130640144521314266423536155010312402055264541366132421533203604266050,
   31053464213656102426441553603500132312414200540645523361310265642136345024]

def tres74 : List Nat :=
  [13630051130342052045423261461655303100240466525325141363016013404226004542,
   3253451120114665014423620603365232012014165440501541332065532201226346140,
   42435116220415034520266130365513350012006442665404255101634062301152264313,
   42535116220415034520266130365513350012006442665404255101634062301152264613,
   43134152034310160622305625546501341012023420653661560411505202434016234243,
   43164152034310160622305625546501341012023420653661560411505202434016235243,
   53164152034310160622305625546501341012023420653661560411505202434016235246,
   43134152034310160622306625546501341012023420653661550411505202434016234243,
   43164152034310160622306625546501341012023420653661550411505202434016235243,
   53164152034310160622306625546501341012023420653661550411505202434016235246,
   43135152034310160622306625546501341012023420653661550411505202434016264243,
   44135152034310160622306625546501341012023420653661550411505202434016264233,
   43145152034310160622306625546501341012023420653661550411505202434016263243,
   53134152044310160622305625546501341012023420653661560411505202433016234246,
   53164152044310160622305625546501341012023420653661560411505202433016235246,
   53134152044310160622306625546501341012023420653661550411505202433016234246,
   53164152044310160622306625546501341012023420653661550411505202433016235246,
   53164252044310160622306625546501341012023420653661550411505202433016135246,
   44023411523156202406164553603560132312414205640546635250310156241622341033,
   65003141533426236145010232400536561312425654600314102063254151344623240065,
   36355163341026105122544300626034516312452634051500433611260251023445266454]

def lista74 (w : Nat) : List Nat :=
  (List.range 74).map fun i => (w / 10^(73-i)) % 10

abbrev Bloqueo74 (w : List Nat) : Prop :=
  ∀ z ∈ List.range 7, ∃ d ∈ List.range 25, 1 ≤ d ∧ ∃ y ∈ List.range 7,
    (pintar w (75-3*d) = z ∨ pintar w (75-3*d) = y) ∧
    (pintar w (75-2*d) = z ∨ pintar w (75-2*d) = y) ∧
    (pintar w (75-d) = z ∨ pintar w (75-d) = y)

set_option maxHeartbeats 2000000 in
theorem ejemplos74 :
    (∀ x ∈ dos74, Testigo 74 7 2 (lista74 x)) ∧
    (∀ x ∈ tres74, Testigo 74 7 3 (lista74 x)) := by
  simp only [dos74, tres74, List.forall_mem_cons, List.not_mem_nil,
    false_implies, implies_true, and_true]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

set_option maxHeartbeats 2000000 in
theorem bloqueadas74 : ∀ x ∈ dos74 ++ tres74, Bloqueo74 (lista74 x) := by
  simp only [List.forall_mem_append, dos74, tres74, List.forall_mem_cons,
    List.not_mem_nil, false_implies, implies_true, and_true]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

theorem simetrica74 : Simetrica 74 7 :=
  ⟨_, testigoSimetrico (ejemplos74.1 dos74[0]! (by decide))⟩

theorem simetrica78 : Simetrica 78 8 :=
  ⟨_, testigoSimetrico (w:=[7,7] ++ lista74 dos74[0]! ++ [7,7]) (p:=2) (by decide +kernel)⟩

/-- Solo la exhaustividad de la lista se comprueba fuera del núcleo. -/
def Clasificacion74 : Prop :=
  ∀ c, Colorea 74 7 c → Refleja 74 7 c → ∃ x ∈ dos74 ++ tres74, ∃ f : Nat → Nat,
    (∀ y, y < 7 → ∃ z, z < 7 ∧ f z = y) ∧
    ∀ i, 1 ≤ i → i ≤ 74 → c i = f (pintar (lista74 x) i)

theorem noProlonga74 (clasificacion : Clasificacion74) {c : Nat → Nat}
    (h : Colorea 75 7 c) (r : Refleja 74 7 c) : False := by
  have hc : Colorea 74 7 c :=
    ⟨fun i hi hin => h.1 i hi (by omega), fun a d ha hd hl => h.2 a d ha hd (by omega)⟩
  obtain ⟨x, hx, f, sobre, hr⟩ := clasificacion c hc r
  obtain ⟨z, hz, eq⟩ := sobre (c 75) (h.1 75 (by decide) (by decide))
  obtain ⟨d, hd, hd1, y, _, h1, h2, h3⟩ := bloqueadas74 x hx z (List.mem_range.mpr hz)
  have hd25 := List.mem_range.mp hd
  have paso (i : Nat) (hi : 1 ≤ i) (hin : i ≤ 74)
      (ho : pintar (lista74 x) i = z ∨ pintar (lista74 x) i = y) :
      c i = f z ∨ c i = f y := by
    rw [hr i hi hin]
    exact ho.imp (congrArg f) (congrArg f)
  have fila := h.2 (75-3*d) d (by omega) hd1 (by omega)
  rw [show 75-3*d+d = 75-2*d by omega, show 75-3*d+2*d = 75-d by omega,
      show 75-3*d+3*d = 75 by omega] at fila
  exact Nat.not_lt.mpr fila (dos _ _ _ _ (f z) (f y)
    (paso _ (by omega) (by omega) h1) (paso _ (by omega) (by omega) h2)
    (paso _ (by omega) (by omega) h3) (Or.inl eq.symm))

theorem limitePar (clasificacion : Clasificacion74) (t : Nat) :
    ¬ Simetrica (76+2*t) 7 := by
  rintro ⟨c, hc, hr⟩
  rw [show 76+2*t = 74+2*(t+1) by omega] at hc hr
  apply noProlonga74 clasificacion _ (recortar (n:=74) (t:=t+1) hc hr).2
  refine ⟨fun i hi hin => hc.1 _ (by omega) (by omega), ?_⟩
  intro a d ha hd had
  have e := hc.2 (a+(t+1)) d (by omega) hd (by omega)
  rw [show a+(t+1)+d = a+d+(t+1) by omega, show a+(t+1)+2*d = a+2*d+(t+1) by omega,
      show a+(t+1)+3*d = a+3*d+(t+1) by omega] at e
  exact e

theorem maximoReflexion (h71 : Clasificacion71) (h74 : Clasificacion74) :
    Simetrica 74 7 ∧ ∀ n, 74 < n → ¬ Simetrica n 7 := by
  refine ⟨simetrica74, ?_⟩
  intro n hn
  by_cases par : n % 2 = 0
  · have eq : n = 76+2*((n-76)/2) := by omega
    exact eq.symm ▸ limitePar h74 ((n-76)/2)
  · have eq : n = 73+2*((n-73)/2) := by omega
    exact eq.symm ▸ limiteImpar h71 ((n-73)/2)

theorem minimoReflexion78 (h74 : Clasificacion74) :
    Simetrica 78 8 ∧ ¬ Simetrica 78 7 :=
  ⟨simetrica78, limitePar h74 1⟩

#print axioms ejemplos74
#print axioms bloqueadas74
#print axioms simetrica74
#print axioms simetrica78
#print axioms noProlonga74
#print axioms limitePar
#print axioms maximoReflexion
#print axioms minimoReflexion78

end Erdos160
