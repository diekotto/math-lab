module

public import Erdos160.Reflexion
public import Erdos160.Controles

@[expose] public section
namespace Erdos160.Seis

def EnTramo (c w f : Nat → Nat) (s m : Nat) : Prop :=
  ∀ i, 1 ≤ i → i ≤ m → c (s+i) = f (w i)

def mala (w : Nat → Nat) (a d : Nat) : Bool :=
  let x := w a
  let b := w (a+d)
  let c := w (a+2*d)
  let e := w (a+3*d)
  let y := if b ≠ x then b else if c ≠ x then c else e
  decide ((b = x ∨ b = y) ∧ (c = x ∨ c = y) ∧ (e = x ∨ e = y))

theorem fila {c f w : Nat → Nat} {s m n k a d : Nat} (h : Colorea n k c)
    (ht : EnTramo c w f s m) (hm : s+m ≤ n)
    (ha : 1 ≤ a) (hd : 1 ≤ d) (hb : a+3*d ≤ m) : mala w a d = false := by
  let x := w a
  let y := if w (a+d) ≠ x then w (a+d) else if w (a+2*d) ≠ x then w (a+2*d) else w (a+3*d)
  apply Bool.eq_false_iff.mpr
  intro err
  have he : (w (a+d) = x ∨ w (a+d) = y) ∧ (w (a+2*d) = x ∨ w (a+2*d) = y) ∧
      (w (a+3*d) = x ∨ w (a+3*d) = y) := of_decide_eq_true err
  have paso (i : Nat) (hi : 1 ≤ i) (hj : i ≤ m) (e : w i = x ∨ w i = y) :
      c (s+i) = f x ∨ c (s+i) = f y := by
    rw [ht i hi hj]
    exact e.imp (congrArg f) (congrArg f)
  have ok := h.2 (s+a) d (by omega) hd (by omega)
  simp only [Nat.add_assoc] at ok
  exact Nat.not_lt.mpr ok (dos _ _ _ _ (f x) (f y)
    (Or.inl (ht a ha (by omega))) (paso _ (by omega) (by omega) he.1)
    (paso _ (by omega) (by omega) he.2.1) (paso _ (by omega) (by omega) he.2.2))

def agregar (izq : Bool) (w : Nat → Nat) (m z i : Nat) : Nat :=
  if izq then (if i = 1 then z else w (i-1)) else (if i = m+1 then z else w i)

/-- Se intenta una cifra en cada extremo. Solo cambian las filas que tocan ese extremo. -/
def comprobar (fin : (Nat → Nat) → Bool) (k : Nat) : Nat → Nat → (Nat → Nat) → Bool
  | 0, _, w => fin w
  | t+1, m, w => [false,true].all fun izq => (List.range k).all fun z =>
    let v := agregar izq w m z
    ((List.range (m/3)).any fun j => mala v (if izq then 1 else m+1-3*(j+1)) (j+1)) ||
      comprobar fin k t (m+1) v

theorem completar {fin : (Nat → Nat) → Bool} {c f : Nat → Nat} {n k : Nat} (h : Colorea n k c)
    (hf : ∀ y, y < k → ∃ z, z < k ∧ f z = y)
    (t : Nat) {s m : Nat} {w : Nat → Nat} (ht : EnTramo c w f s m)
    (hm : s+m ≤ n) (veto : comprobar fin k t m w = true) (hlen : m+t ≤ n) :
    ∃ r v, r+(m+t) ≤ n ∧ EnTramo c v f r (m+t) ∧ fin v = true := by
  induction t generalizing s m w with
  | zero => exact ⟨s,w,hm,ht,veto⟩
  | succ t ih =>
    let izq := decide (s ≠ 0)
    let r := s-1
    let p := if s = 0 then s+m+1 else s
    obtain ⟨z,hz,eq⟩ := hf (c p) (h.1 p (by unfold p; split <;> omega)
      (by unfold p; split <;> omega))
    have hr : r+(m+1) ≤ n := by unfold r; omega
    have hu : EnTramo c (agregar izq w m z) f r (m+1) := by
      intro i hi hj
      by_cases hs : s = 0
      · simp [izq, hs, r, agregar]
        by_cases he : i = m+1
        · simpa [he,p,hs] using eq.symm
        · simpa [hs,he] using ht i hi (by omega)
      · simp [izq, hs, agregar]
        by_cases he : i = 1
        · simp only [he, ite_true]
          rw [show r+1 = s by unfold r; omega]
          simpa [p,hs] using eq.symm
        · simp only [he, ite_false]
          rw [show r+i = s+(i-1) by unfold r; omega]
          exact ht _ (by omega) (by omega)
    rw [comprobar] at veto
    have hside : izq ∈ [false,true] := by cases izq <;> simp
    have intento := List.all_eq_true.mp (List.all_eq_true.mp veto izq hside)
      z (List.mem_range.mpr hz)
    rcases Bool.or_eq_true_iff.mp intento with mal | recu
    · obtain ⟨j,hj,hbad⟩ := List.any_eq_true.mp mal
      have := List.mem_range.mp hj
      have hgood := fila (a:=if izq then 1 else m+1-3*(j+1)) (d:=j+1) h hu hr
        (by split <;> omega) (by omega) (by split <;> omega)
      exact False.elim (Bool.false_ne_true (hgood.symm.trans hbad))
    · rw [show m + (t+1) = m+1+t by omega]
      exact ih hu hr recu (by omega)

abbrev sinExtension := comprobar (fun _ => false)

theorem limite {c f : Nat → Nat} {n k : Nat} (h : Colorea n k c)
    (hf : ∀ y, y < k → ∃ z, z < k ∧ f z = y)
    (t : Nat) {s m : Nat} {w : Nat → Nat} (ht : EnTramo c w f s m)
    (hm : s+m ≤ n) (veto : sinExtension k t m w = true) : n < m+t := by
  apply Nat.lt_of_not_le
  intro hn
  obtain ⟨_,_,_,_,he⟩ := completar h hf t ht hm veto hn
  exact Bool.false_ne_true he

theorem renombrar (g : Nat → Nat) (hg : Function.Injective g) (l : List Nat) :
    (l.map g).eraseDups.length = l.eraseDups.length := by
  match l with
  | [] => rfl
  | a :: xs =>
    have comp : ((fun b => !(b == g a)) ∘ g) = (fun b => !(b == a)) := by
      funext b
      by_cases h : b = a
      · simp [h]
      · simp [Function.comp, beq_eq_false_iff_ne.mpr h,
          beq_eq_false_iff_ne.mpr (show g b ≠ g a from fun he => h (hg he))]
    rw [List.map_cons, List.eraseDups_cons, List.eraseDups_cons, List.filter_map, comp,
      List.length_cons, List.length_cons, renombrar g hg]
termination_by l.length
decreasing_by exact Nat.lt_succ_of_le (List.length_filter_le _ _)

def cambia (z x : Nat) : Nat := if x = 6 then z else if x = z then 6 else x

theorem doble (z : Nat) : Function.LeftInverse (cambia z) (cambia z) := by
  intro x
  unfold cambia
  repeat' first | omega | split

def cifra (x i : Nat) := x / 10^(53-i) % 10

/-- La exhaustividad a longitud 53 se contrasta con dos recorridos externos. -/
def Exhaustiva (xs : List Nat) : Prop :=
  ∀ c, Colorea 53 6 c → ∃ x ∈ xs, ∃ f : Nat → Nat,
    (∀ y, y < 6 → ∃ z, z < 6 ∧ f z = y) ∧ EnTramo c (cifra x) f 0 53

theorem acotarSeis {xs : List Nat} (hc : Exhaustiva xs)
    (test : ∀ x ∈ xs, sinExtension 6 1 53 (cifra x) = true)
    {n : Nat} {c : Nat → Nat} (h : Colorea n 6 c) : n ≤ 53 := by
  by_cases hn : 53 ≤ n
  · have h53 : Colorea 53 6 c := ⟨fun i hi hi' => h.1 i hi (by omega),
      fun a d ha hd hb => h.2 a d ha hd (by omega)⟩
    obtain ⟨x,hx,f,hf,he⟩ := hc c h53
    exact Nat.le_of_lt_succ (limite h hf 1 he (by omega) (test x hx))
  · omega

def Falta (c : Nat → Nat) (s : Nat) : Prop :=
  ∃ z, z < 7 ∧ ∀ i, 1 ≤ i → i ≤ 53 → c (s+i) ≠ z

theorem leerTramo {xs : List Nat} (hc : Exhaustiva xs)
    (digits : ∀ x ∈ xs, ∀ i ∈ List.range 53, cifra x (i+1) < 6)
    {n s : Nat} {c : Nat → Nat} (h : Colorea n 7 c)
    (hs : s+53 ≤ n) (ha : Falta c s) :
    ∃ x ∈ xs, ∃ g : Nat → Nat, (∀ y, y < 7 → ∃ j, j < 7 ∧ g j = y) ∧
      EnTramo c (cifra x) g s 53 := by
  obtain ⟨z,hz,hz'⟩ := ha
  have hw : Colorea 53 6 (fun i => cambia z (c (s+i))) := by
    constructor
    · intro i hi hj
      have gap := hz' i hi hj
      have := h.1 (s+i) (by omega) (by omega)
      simp only [cambia]
      repeat' first | omega | split
    · intro a d ha hd hb
      have hr := h.2 (s+a) d (by omega) hd (by omega)
      simp only [Nat.add_assoc] at hr
      rw [← renombrar (cambia z) (doble z).injective] at hr
      exact hr
  obtain ⟨x,hx,f,hf,he⟩ := hc _ hw
  let g := fun j => cambia z (if j = 6 then 6 else f j)
  have hg (y : Nat) (hy : y < 7) : ∃ j, j < 7 ∧ g j = y := by
    have hu := doble z y
    by_cases h6 : cambia z y = 6
    · exact ⟨6,by decide,by simpa only [g,h6,ite_true] using hu⟩
    · have hlt : cambia z y < 6 := by
        have hle : cambia z y < 7 := by unfold cambia; repeat' first | omega | split
        omega
      obtain ⟨j,hj,hj'⟩ := hf _ hlt
      refine ⟨j,by omega,?_⟩
      simp only [g,show j ≠ 6 by omega,ite_false,hj']
      exact hu
  have hv : EnTramo c (cifra x) g s 53 := by
    intro i hi hj
    have hr := he i hi hj
    simp only [Nat.zero_add] at hr
    have hx6 : cifra x i < 6 := by
      simpa only [Nat.sub_add_cancel hi] using (digits x hx (i-1) (List.mem_range.mpr (by omega)))
    simp only [g,show cifra x i ≠ 6 by omega,ite_false,← hr]
    exact (doble z _).symm
  exact ⟨x,hx,g,hg,hv⟩
def ejemplo58 (i : Nat) : Nat :=
  120034542132526645363115414223635664135311262462356241451 / 10^(58-i) % 10

def directa (i : Nat) := [6,4,3,0,1,2,5][i]!
def inversa (i : Nat) := [6,0,3,5,2,1,4][i]!

def encaja (v : Nat → Nat) : Bool :=
  ((List.range 58).all fun j => v (j+1) == directa (ejemplo58 (j+1))) ||
  ((List.range 58).all fun j => v (j+1) == inversa (ejemplo58 (59-(j+1))))

def terminal (v : Nat → Nat) : Bool := encaja v && sinExtension 7 1 58 v

def Permuta (f : Nat → Nat) : Prop :=
  ∀ y, y < 7 → ∃ z, z < 7 ∧ f z = y

theorem nombres (g : Nat → Nat) (hg : Permuta g) (p : Nat → Nat)
    (hp : ∀ i ∈ List.range 7, ∃ j ∈ List.range 7, p j = i) : Permuta (g ∘ p) := by
  intro y hy
  obtain ⟨i,hi,he⟩ := hg y hy
  obtain ⟨j,hj,hp'⟩ := hp i (List.mem_range.mpr hi)
  exact ⟨j, List.mem_range.mp hj, by simpa only [Function.comp_apply,hp'] using he⟩

theorem coincide {c v g : Nat → Nat} (hg : Permuta g) (ht : EnTramo c v g 0 58)
    (he : encaja v = true) :
    ∃ f, Permuta f ∧ ((∀ i, 1 ≤ i → i ≤ 58 → c i = f (ejemplo58 i)) ∨
      (∀ i, 1 ≤ i → i ≤ 58 → c i = f (ejemplo58 (59-i)))) := by
  rcases Bool.or_eq_true_iff.mp he with ha | hb
  · refine ⟨_, nombres g hg directa (by decide +kernel), Or.inl ?_⟩
    intro i hi hj
    have hu := eq_of_beq (List.all_eq_true.mp ha (i-1) (List.mem_range.mpr (by omega)))
    rw [Nat.sub_add_cancel hi] at hu
    simpa only [Nat.zero_add, hu, Function.comp_apply] using (ht i hi hj)
  · refine ⟨_, nombres g hg inversa (by decide +kernel), Or.inr ?_⟩
    intro i hi hj
    have hu := eq_of_beq (List.all_eq_true.mp hb (i-1) (List.mem_range.mpr (by omega)))
    rw [Nat.sub_add_cancel hi] at hu
    simpa only [Nat.zero_add, hu, Function.comp_apply] using (ht i hi hj)

def datos : List Nat :=
  [120134305045532544122403320551351214403043252051315,
   1021334223550242140103315504552024341341132250450215,
   1021343244151205300144234352210153002410412535021412,
   1021343244151205300144234352210153002410412535021415,
   1021343244151205300144234352210153002410412535023412,
   1021343244151205300144234352210153002410412535023415,
   1023114221443252350301134405442025153153312240540234,
   1023114221550242340301135504552024143143312250450235,
   1023114221553242340301135504552024143143312250450235,
   1023413422535102440130311525341224054310205254034153,
   1023441224553212310304435501552021413413342250150235,
   1023445224110252350304431105112025453453342210510231,
   1023445224553212310304435501552021413413342250150235,
   1023451045345422010235510504432312205013554140243130,
   1023451045345422010235510504432312205013554140243134,
   1023451045345422010235510504432312205013554240103134,
   1023451045345422010235510504432312205013554240143130,
   1023451045345422010235510504432312205013554240143134,
   1023451045345422010235510504432312205013554240203134,
   1023451045345422010235510504432312205013554240243130,
   1023451045345422010235510504432312205013554240243134,
   1023451045345422010235510504432312205310554240143134,
   1023451045345422010235510504432312205310554240243134,
   1023451045345422010235510504432312205313554240103134,
   1023451045345422010235510504432312205313554240143130,
   1023451045345422010235510504432312205313554240143134,
   1023451045345422010235510504432312205313554240203134,
   1023451045345422010235510504432312205313554240243130,
   1023451045345422010235510504432312205313554240243134,
   1023451045345422010235510504432312205513554140243130,
   1023451045345422010235510504432312205513554140243134,
   1023453422131502440530355121345224014350201214034513,
   1201234315145530544200413301552352024413143050152325,
   1202341534234300515024415453320210054412443135032123,
   1202341534234300515024415453320210054412443135032125,
   1202341534234300515024415453320210054512443135032123,
   1202341534234300515024415453320210054512443135032125,
   1203451245345400212035512524430310025213554042023134,
   1203451245345400212035512524430310025213554042043132,
   1203451245345400212035512524430310025213554042043134,
   1203451245345400212035512524430310025213554042123134,
   1203451245345400212035512524430310025213554042143132,
   1203451245345400212035512524430310025213554042143134,
   1203451245345400212035512524430310025213554142043132,
   1203451245345400212035512524430310025213554142043134,
   1203451245345400212035512524430310025312554042043134,
   1203451245345400212035512524430310025312554042143134,
   1203451245345400212035512524430310025313554042023134,
   1203451245345400212035512524430310025313554042043132,
   1203451245345400212035512524430310025313554042043134,
   1203451245345400212035512524430310025313554042123134,
   1203451245345400212035512524430310025313554042143132,
   1203451245345400212035512524430310025313554042143134,
   1203451245345400212035512524430310025513554142043132,
   1203451245345400212035512524430310025513554142043134,
   1210230405512153442141003532551432344050150325014321,
   1210230405512153442141003532551432344050150325014323,
   1210230405512153442141003532551432344050150325014324,
   1210230405512353442141003532551432344050150325014321,
   1210230405512353442141003532551432344050150325014323,
   1210230405512353442141003532551432344050150325014324,
   1210230405532153442141003532551432344050150325014321,
   1210230405532153442141003532551432344050150325014323,
   1210230405532153442141003532551432344050150325014324,
   1210340205512454332131004542551342433050150425013123,
   1210340205512454332131004542551342433050150425013124,
   1210340205512454332131004542551342433050150425013421,
   1210340205512454332131004542551342433050150425013423,
   1210340205512454332131004542551342433050150425013424,
   1210340205512554332131004542551342433050150425013123,
   1210340205512554332131004542551342433050150425013124,
   1210340205512554332131004542551342433050150425013421,
   1210340205512554332131004542551342433050150425013423,
   1210340205512554332131004542551342433050150425013424,
   1210340305512154332131004542551342433050150425013421,
   1210340305512154332131004542551342433050150425013423,
   1210340305512154332131004542551342433050150425013424,
   1210340305512454332131004542551342433050150425013421,
   1210340305512454332131004542551342433050150425013423,
   1210340305512454332131004542551342433050150425013424,
   1210340305542154332131004542551342433050150425013421,
   1210340305542154332131004542551342433050150425013423,
   1210340305542154332131004542551342433050150425013424,
   1210340425323551410210034223544155042005303252132134,
   1210340425323551410210034223544155042005303252134133,
   1210340425323551410210034223544155042005303252134134,
   1210344504121525332103024453412150533012530445241015,
   1210344504121525332103024453412150533012530445241025,
   1210344504121525332104024453412150533012530445241015,
   1210344504121525332104024453412150533012530445241025,
   1210344504121525332105024453412150533012530445241015,
   1210344504121525332105024453412150533012530445241025,
   1210345401231203354131004525022133543014122052510313,
   1210345401231203354131004525022133543014122052510314,
   1210345401231203354131004525022133543014122052530314,
   1213203435512050442141330502551402044353153025314020,
   1213203435512050442141330502551402044353153025314021,
   1213203435512050442141330502551402044353153025314024,
   1213203435512150442141330502551402044353153025314020,
   1213203435512150442141330502551402044353153025314021,
   1213203435512150442141330502551402044353153025314024,
   1213230405512153442141003532551432344050150325014321,
   1213230405512153442141003532551432344050150325014323,
   1213230405512153442141003532551432344050150325014324,
   1213230405512353442141003532551432344050150325014321,
   1213230405512353442141003532551432344050150325014323,
   1213230405512353442141003532551432344050150325014324,
   1213403235512050442141330502551402044353153025314020,
   1213403235512050442141330502551402044353153025314021,
   1213403235512050442141330502551402044353153025314024,
   1213403235512050442141330502551402044353153025314120,
   1213403235512050442141330502551402044353153025314124,
   1213403235512550442141330502551402044353153025314020,
   1213403235512550442141330502551402044353153025314021,
   1213403235512550442141330502551402044353153025314024,
   1213403235512550442141330502551402044353153025314120,
   1213403235512550442141330502551402044353153025314124,
   1213403325041255020141350334202145504014132033520412,
   1213403325041255020141350334202145504014132033521412,
   1213403325041255020141350334202145504014132033525412,
   1213403325041255020141350334232145504014132033520412,
   1213403325041255020141350334232145504014132033521412,
   1213403325041255020141350334232145504014132033525412,
   1213403325041255020141350334252145504014132033520412,
   1213403325041255020141350334252145504014132033521412,
   1213403325041255020141350334252145504014132033525412,
   1213403435512050442141330502551402044353153025314020,
   1213403435512050442141330502551402044353153025314021,
   1213403435512050442141330502551402044353153025314024,
   1213403435512150442141330502551402044353153025314020,
   1213403435512150442141330502551402044353153025314021,
   1213403435512150442141330502551402044353153025314024,
   1213405031241234450141330525322144504310122352513410,
   1213405031241234450141330525322144504310122352513414,
   1213405031241234450141330525322144504310122352543410,
   1213430405512153442141003532551432344050150325014321,
   1213430405512153442141003532551432344050150325014323,
   1213430405512153442141003532551432344050150325014324,
   1213430405512353442141003532551432344050150325014321,
   1213430405512353442141003532551432344050150325014323,
   1213430405512353442141003532551432344050150325014324,
   1230344504121525332103024453412150533012530445241015,
   1230344504121525332103024453412150533012530445241025,
   1230344504121525332104024453412150533012530445241015,
   1230344504121525332104024453412150533012530445241025,
   1230344504121525332105024453412150533012530445241015,
   1230344504121525332105024453412150533012530445241025,
   1230430225114514542320043001553134124210052205512343,
   1230430225114514542320043001553134124210052205512353,
   1230430225114514542320043001553134124210052245512343,
   1230430225114514542320043001553134124210052245512353,
   1230430225114514542320043001553134124230052245512303,
   1230430225114514542320043001553134124230052245512313,
   1230430225114514542320043001553134124230052245512353,
   1230431514542031435523015122040243354210155302305414,
   1230431514542031435523015122040243354210155302305424,
   1230451245045433212305512524403013325010554342120104,
   1230451245045433212305512524403013325010554342140102,
   1230451245045433212305512524403013325010554342140104,
   1230451245045433212305512524403013325010554342320104,
   1230451245045433212305512524403013325010554342340102,
   1230451245045433212305512524403013325010554342340104,
   1230451245045433212305512524403013325012554342140104,
   1230451245045433212305512524403013325012554342340104,
   1230451245045433212305512524403013325210554142340102,
   1230451245045433212305512524403013325210554142340104,
   1230451245045433212305512524403013325210554342120104,
   1230451245045433212305512524403013325210554342140102,
   1230451245045433212305512524403013325210554342140104,
   1230451245045433212305512524403013325210554342320104,
   1230451245045433212305512524403013325210554342340102,
   1230451245045433212305512524403013325210554342340104,
   1230451245045433212305512524403013325510554142340102,
   1230451245045433212305512524403013325510554142340104,
   1230453501241204435141005323022144354015122032310414,
   1230453501241204435141005323022144354015122032310415,
   1230455305121323442103025534512130344012340553251013,
   1230455305121323442104025534512130344012340553251013,
   1230455305121323442105025534512130344012340553251013,
   1231234315145530544200413301552352024413143050152325,
   1231454355101320422155345403312104223512513040231510,
   1231454355101320422155345403312104223512513040231513,
   1231454355101320422155345403312104223512513040234510,
   1231454355101320422155345403312104223512513040234513,
   1232451045245433010325510504423213305012554140342120,
   1232451045245433010325510504423213305012554140342124,
   1232451045245433010325510504423213305512554140342120,
   1232451045245433010325510504423213305512554140342124,
   1232454355101320422155345403312104223512513040231510,
   1232454355101320422155345403312104223512513040231513,
   1234104425013255020313450441202315501031342044523132,
   1234104425013255020313450441202315501031342044525132,
   1234104425013255020313450441242315501031342044523132,
   1234104425013255020313450441242315501031342044525132,
   1234104425013255020313450441252315501031342044523132,
   1234104425013255020313450441252315501031342044525132,
   1234503041251245530151440323422155305410122432314510,
   1234503041251245530151440323422155305410122432314515]


set_option maxRecDepth 2000 in
theorem recuento : datos.length = 198 ∧ datos.Nodup := by decide +kernel

abbrev Valida (x : Nat) : Prop :=
  (∀ i ∈ List.range 53, cifra x (i+1) < 6) ∧
  ∀ d ∈ List.range 18, d > 0 → ∀ i ∈ List.range (53-3*d),
    let a := i+1
    3 ≤ [cifra x a,cifra x (a+d),cifra x (a+2*d),cifra x (a+3*d)].eraseDups.length

set_option maxHeartbeats 6000000 in
set_option maxRecDepth 4096 in
theorem controles : ∀ x ∈ datos, Valida x ∧
    sinExtension 6 1 53 (cifra x) = true ∧ comprobar terminal 7 5 53 (cifra x) = true := by
  simp only [datos, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

theorem validas : ∀ x ∈ datos, Valida x := fun x hx => (controles x hx).1

theorem paleta : ∀ x ∈ datos, ∀ i ∈ List.range 53, cifra x (i+1) < 6 :=
  fun x hx => (validas x hx).1

theorem colorea53 (x : Nat) (hx : x ∈ datos) : Colorea 53 6 (cifra x) := by
  constructor
  · intro i hi hj
    simpa only [Nat.sub_add_cancel hi] using (paleta x hx (i-1) (List.mem_range.mpr (by omega)))
  · intro a d ha hd hb
    simpa only [Nat.sub_add_cancel ha] using
      ((validas x hx).2 d (List.mem_range.mpr (by omega)) hd (a-1) (List.mem_range.mpr (by omega)))

theorem sinUna : ∀ x ∈ datos, sinExtension 6 1 53 (cifra x) = true :=
  fun x hx => (controles x hx).2.1

theorem hasta58 : ∀ x ∈ datos, comprobar terminal 7 5 53 (cifra x) = true :=
  fun x hx => (controles x hx).2.2

theorem conSeisEn53 : ∃ c, Colorea 53 6 c :=
  ⟨_, colorea53 datos[0]! (by decide)⟩

theorem maximoSeis (hc : Exhaustiva datos) {n : Nat} {c : Nat → Nat}
    (h : Colorea n 6 c) : n ≤ 53 :=
  acotarSeis hc sinUna h

theorem sieteNecesarios (hc : Exhaustiva datos) {n k : Nat} (hn : 54 ≤ n)
    {c : Nat → Nat} (h : Colorea n k c) : 7 ≤ k := by
  apply Nat.le_of_not_gt
  intro hk
  have h6 : Colorea n 6 c := ⟨fun i hi hj => Nat.lt_of_lt_of_le (h.1 i hi hj)
    (show k ≤ 6 by omega), h.2⟩
  have := maximoSeis hc h6
  omega

theorem cotas79 (hc : Exhaustiva datos) :
    (∃ c, Colorea 79 8 c) ∧ (∀ k c, Colorea 79 k c → 7 ≤ k) :=
  ⟨ochoEn79, fun _ _ h => sieteNecesarios hc (by decide) h⟩

theorem intervalo (hc : Exhaustiva datos) {n : Nat} (ha : 54 ≤ n) (hb : n ≤ 78) :
    (∃ c, Colorea n 7 c) ∧ (∀ k c, Colorea n k c → 7 ≤ k) := by
  obtain ⟨c,h⟩ := sieteEn78
  exact ⟨⟨c,fun i hi hj => h.1 i hi (by omega),
    fun a d h₁ h₂ h₃ => h.2 a d h₁ h₂ (by omega)⟩, fun _ _ h' => sieteNecesarios hc ha h'⟩

theorem maximoTramo (hc : Exhaustiva datos) {n s : Nat} {c : Nat → Nat}
    (h : Colorea n 7 c) (hs : s+53 ≤ n) (ha : Falta c s) : n ≤ 58 := by
  by_cases hn : 58 ≤ n
  · obtain ⟨x,hx,g,hg,ht⟩ := leerTramo hc paleta h hs ha
    obtain ⟨r,v,hr,hv,he⟩ := completar h hg 5 ht hs (hasta58 x hx) hn
    exact Nat.le_of_lt_succ (limite h hg 1 hv hr (Bool.and_eq_true_iff.mp he).2)
  · omega

theorem unica58 (hc : Exhaustiva datos) {s : Nat} {c : Nat → Nat}
    (h : Colorea 58 7 c) (hs : s+53 ≤ 58) (ha : Falta c s) :
    ∃ f, Permuta f ∧ ((∀ i, 1 ≤ i → i ≤ 58 → c i = f (ejemplo58 i)) ∨
      (∀ i, 1 ≤ i → i ≤ 58 → c i = f (ejemplo58 (59-i)))) := by
  obtain ⟨x,hx,g,hg,ht⟩ := leerTramo hc paleta h hs ha
  obtain ⟨r,v,hr,hv,he⟩ := completar h hg 5 ht hs (hasta58 x hx) (by decide)
  rw [show r = 0 by omega] at hv
  exact coincide hg hv (Bool.and_eq_true_iff.mp he).1

theorem todoTramo (hc : Exhaustiva datos) {n s : Nat} {c : Nat → Nat}
    (h : Colorea n 7 c) (hn : 59 ≤ n) (hs : s+53 ≤ n) :
    ∀ z, z < 7 → ∃ i, 1 ≤ i ∧ i ≤ 53 ∧ c (s+i) = z := by
  intro z hz
  apply Classical.byContradiction
  intro neg
  have := maximoTramo hc h hs ⟨z,hz,fun i hi hj e => neg ⟨i,hi,hj,e⟩⟩
  omega

theorem alcanza58 : ∃ c, Colorea 58 7 c ∧ Falta c 5 := by
  let w := (List.range 58).map fun i => ejemplo58 (i+1)
  have noCero : ∀ i ∈ List.range 53, pintar w (5+(i+1)) ≠ 0 := by decide +kernel
  refine ⟨pintar w, desdeLista (by decide +kernel), 0, by decide, ?_⟩
  intro i hi hj
  simpa only [Nat.sub_add_cancel hi] using (noCero (i-1) (List.mem_range.mpr (by omega)))

#print axioms recuento
#print axioms limite
#print axioms validas
#print axioms colorea53
#print axioms sinUna
#print axioms hasta58
#print axioms unica58
#print axioms conSeisEn53
#print axioms maximoSeis
#print axioms sieteNecesarios
#print axioms cotas79
#print axioms intervalo
#print axioms maximoTramo
#print axioms todoTramo
#print axioms alcanza58

end Erdos160.Seis
