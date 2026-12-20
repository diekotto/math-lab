module

public import Erdos160.Problema

@[expose] public section
namespace Erdos160.Marcas

/-- El cero en la prescripción deja el punto libre. En los testigos es un color. -/
def base : Nat := 5066056600050500606550000000600660065500055000000000000000660556006505000056605
def nueve : Nat := 5266456610751504636554228437620661365582355010772174130043662556126575488356605

def otras : List (Nat × Nat) :=
  [(5066056600050500606550000000600660065500055000000000000000660550066505000056605,
    5166356627752503646557101241610662365537455270731140743224662551066515722456675),
   (5650600556000505606006000000000005500556006600000600060000005560550060600050665,
    5650612556244535636726773120240145501556706643321674162134305562557463670057665),
   (5650600556000505606006000000000055000506506600000660060000500550050000660050665,
    5650602556733525616016470742210255343546576602331662167074532550354420667157665)]

def libres : List Nat := [6, 12, 14, 21, 37, 38, 59]
def maximas : List (List Nat) :=
  [[6, 12], [6, 14], [6, 37], [12, 38], [14, 21, 59], [14, 38], [21, 37], [37, 38]]

def testigos : List (List Nat × Nat) :=
  [([1], 7066156673752511646557074240610662365531255373201417423312660556406535720756635),
   ([3], 5326456602054514606550417732612660365541355404771210037723661556246545037156615),
   ([4], 5362456610150524616551427730620661365542355414772021137703662556046545137256615),
   ([6, 21], 5266706642154574616510703324630661265517255312372700413340667556126575443056625),
   ([6, 38], 5266016632350517636553147720610663265144255730701173474232661556406505370356625),
   ([6, 59], 5466706631750520646557244731621660365502155343024174042311762556206575373456605),
   ([7], 5266752633257500616557424734640661365512055713342470114303662556106575077256625),
   ([8], 5366156007450572636551743132621660365547255044212774031003667556316525424356615),
   ([12, 14], 5066356612174432676551012230620664765573455710402321137434667556306505140256615),
   ([12, 21], 5266056673007533616517424734620661365512355710702443114034662556136575377256625),
   ([12, 37], 5766056613140533616551272030620661467547355414207271124403660556376575022356635),
   ([12, 59], 5766156641430530676554772432621660365501755304022177027313464556106525314256675),
   ([14, 37], 5066356612451722646551300727630661267543255143730074140102663556106575273456625),
   ([17], 5266156647450520036557223731621660365504355701714472032723664556406575171356605),
   ([19], 5166056674751531670554232732620661465510355433727003112404667556216545302756635),
   ([20], 5466356617451502646351702303623661465547055100232770143114667556436575220456625),
   ([21, 38], 5266756620254507616544327411630661565217255030442373471030662556146505411256605),
   ([29], 5066756604750543676553212312324661465507455010223711370474660556736545142156635),
   ([32], 5266156603350574626550107122611463465547355402372701034013664556716575032256615),
   ([33], 5466256631352512636550407172621637765504355101344210021727664556246575073356615),
   ([36], 5366756632357504636554102011670662375524355720211700437443667556326575211356605),
   ([37, 59], 5066356604051521676554322737602661464511755403437072103422161556076545240256635),
   ([38, 59], 5066456617154574636552023374640661265320755121303707230147264556706515414356605),
   ([42], 5366456672157520646550334241623667065503135701712420043747662556136515703256625),
   ([43], 5166756624257517626552011730601662465534453723037072203314661556076575240156625),
   ([60], 5266056613150534676557224047620661365532755313702124117307640556726525300456635),
   ([62], 5066256673754504616557273432620664365510455172402347141373662056126525737056645),
   ([63], 5766356614451527606551227330620661465572055173034427172140663516126545003756625),
   ([64], 5266756634457517606550212732621660365504355171472443021174660554336525027756615),
   ([67], 5266756643457507616551243032620661365517455014332721170370662556744505174156605),
   ([68], 5366756617751522636551447030620661365542355144202704130773661556306125274356605),
   ([70], 5766456601054514606550232432621660765531755403224140073317661556246543072756605),
   ([75], 5266056634450523616551727037620664365512355413402723177404662556176505410236625),
   ([76], 5066256672751541636557273130620661465507155470403317742213662556246535730154615),
   ([77], 5266056613351524676557427041620661365532455343707124110312660556406535274256705),
   ([79], 5266056674751521636557023130620661465542155474102327314471660556306545210756642)]

def cifra (x i : Nat) := x / 10^(79-i) % 10

def marcas : List Nat :=
  ((List.range 79).map (·+1)).filter (fun i => cifra base i != 0)

def Admite (p k : Nat) (d : List Nat) : Prop :=
  ∃ c, Colorea 79 k c ∧
    ∀ i, 1 ≤ i → i ≤ 79 → cifra p i ≠ 0 → i ∉ d → c i = cifra p i

abbrev Incl (u v : List Nat) := ∀ i ∈ u, i ∈ v

theorem borrar {p k : Nat} {u v : List Nat} (h : Admite p k u) (sub : Incl u v) :
    Admite p k v := by
  obtain ⟨c, ok, f⟩ := h
  exact ⟨c, ok, fun i a b z hv => f i a b z (fun hi => hv (sub i hi))⟩

abbrev Valida (p k : Nat) (d : List Nat) (w : Nat) : Prop :=
  (∀ j ∈ List.range 79, cifra w (j+1) < k ∧
    (cifra p (j+1) ≠ 0 → j+1 ∉ d → cifra w (j+1) = cifra p (j+1))) ∧
  ∀ r ∈ List.range 26, ∀ j ∈ List.range (79-3*(r+1)),
    let a := j+1
    let s := r+1
    3 ≤ [cifra w a,cifra w (a+s),cifra w (a+2*s),cifra w (a+3*s)].eraseDups.length

theorem usar {p k w : Nat} {d : List Nat} (h : Valida p k d w) : Admite p k d := by
  have punto (i : Nat) (hi : 1 ≤ i) (hi' : i ≤ 79) : cifra w i < k ∧
      (cifra p i ≠ 0 → i ∉ d → cifra w i = cifra p i) := by
    have := h.1 (i-1) (List.mem_range.mpr (by omega))
    rwa [show i-1+1 = i by omega] at this
  refine ⟨cifra w, ⟨fun i a b => (punto i a b).1, ?_⟩, fun i a b => (punto i a b).2⟩
  intro a s ha hs hb
  have := h.2 (s-1) (List.mem_range.mpr (by omega)) (a-1) (List.mem_range.mpr (by omega))
  rwa [show s-1+1 = s by omega, show a-1+1 = a by omega] at this

set_option maxHeartbeats 6000000

theorem conNueve (d : List Nat) : Admite base 9 d :=
  borrar (usar (w:=nueve) (d:=[]) (by decide +kernel)) (by simp [Incl])

theorem conOcho : ∀ t ∈ otras, Admite t.1 8 [] := by
  have h : ∀ t ∈ otras, Valida t.1 8 [] t.2 := by decide +kernel
  exact fun t ht => usar (h t ht)

theorem ejemplos : ∀ t ∈ testigos, Admite base 8 t.1 := by
  have h : ∀ t ∈ testigos, Valida base 8 t.1 t.2 := by decide +kernel
  exact fun t ht => usar (h t ht)

def partes : List Nat → List (List Nat)
  | [] => [[]]
  | i::is => partes is ++ (partes is).map (i :: ·)

theorem proyectar (d xs : List Nat) : xs.filter (· ∈ d) ∈ partes xs := by
  induction xs with
  | nil => simp [partes]
  | cons i xs ih =>
    rw [partes, List.filter_cons]
    split
    · exact List.mem_append_right _ (List.mem_map.mpr ⟨_, ih, rfl⟩)
    · exact List.mem_append_left _ ih

def casos := (partes libres).filter (fun d => decide (∃ m ∈ maximas, Incl d m))

theorem conteo :
    marcas.length = 32 ∧ marcas.Nodup ∧
    casos.length = 19 ∧ casos.Nodup ∧
    (∀ d ∈ casos, d.Nodup ∧ Incl d marcas ∧
      ∀ e ∈ casos, Incl d e → Incl e d → d = e) ∧
    (casos.map List.length).count 0 = 1 ∧ (casos.map List.length).count 1 = 7 ∧
    (casos.map List.length).count 2 = 10 ∧
    casos.filter (fun d => d.length ≥ 3) = [[14,21,59]] := by decide +kernel

/-- Hipótesis externa, basta con ocho exclusiones. -/
def Exclusiones : Prop := ∀ m ∈ maximas, ¬Admite base 8 m

theorem clasificar (neg : Exclusiones) {d : List Nat} (hd : Incl d marcas) :
    ¬Admite base 8 d ↔ ∃ e ∈ casos, ∀ i, i ∈ d ↔ i ∈ e := by
  constructor
  · intro hn
    have descarta (t : List Nat × Nat) (ht : t ∈ testigos) (h : Incl t.1 d) : False :=
      hn (borrar (ejemplos t ht) h)
    have sub : Incl d libres := by
      intro i hi
      have simples : ∀ j ∈ marcas, j ∉ libres → ∃ t ∈ testigos, t.1 = [j] := by decide +kernel
      by_cases hl : i ∈ libres
      · exact hl
      obtain ⟨t, ht, he⟩ := simples i (hd i hi) hl
      exact False.elim (descarta t ht (by simp [he, Incl, hi]))
    let e := libres.filter (· ∈ d)
    have eq (i : Nat) : i ∈ d ↔ i ∈ e :=
      ⟨fun h => List.mem_filter.mpr ⟨sub i h, by simpa using h⟩,
       fun h => of_decide_eq_true (List.mem_filter.mp h).2⟩
    have cubre : ∀ u ∈ partes libres, u ∈ casos ∨ ∃ t ∈ testigos, Incl t.1 u := by decide +kernel
    rcases cubre e (proyectar d libres) with he | ⟨t, ht, h⟩
    · exact ⟨e, he, eq⟩
    · exact False.elim (descarta t ht (fun i hi => (eq i).mpr (h i hi)))
  · rintro ⟨e, he, eq⟩ h
    obtain ⟨m, hm, sub⟩ := of_decide_eq_true (List.mem_filter.mp he).2
    exact neg m hm (borrar h (fun i hi => sub i ((eq i).mp hi)))

theorem minima (neg : Exclusiones) :
    ¬Admite base 8 [14,21,59] ∧
    ∀ i ∈ marcas, i ∉ [14,21,59] → Admite base 8 (i::[14,21,59]) := by
  refine ⟨neg _ (by decide +kernel), ?_⟩
  have h : ∀ i ∈ marcas, i ∉ [14,21,59] →
      ∃ t ∈ testigos, Incl t.1 (i::[14,21,59]) := by decide +kernel
  intro i hi ne
  obtain ⟨t, ht, sub⟩ := h i hi ne
  exact borrar (ejemplos t ht) sub

#print axioms conNueve
#print axioms conOcho
#print axioms ejemplos
#print axioms conteo
#print axioms clasificar
#print axioms minima

end Erdos160.Marcas
