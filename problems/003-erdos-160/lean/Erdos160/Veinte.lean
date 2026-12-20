module

public import Erdos160.Parcial

@[expose] public section
namespace Erdos160.Prescripcion.Veinte
open Std.Tactic.BVDecide

def patron : Patron :=
  [(1, 5), (7, 5), (12, 5), (14, 6), (16, 6),
   (19, 6), (32, 5), (35, 6), (37, 6), (40, 6),
   (44, 6), (47, 6), (49, 6), (50, 5), (61, 5),
   (64, 5), (65, 6), (66, 5), (69, 6), (75, 6)]

def visitas : List Nat :=
  [78, 76, 6, 3, 2, 77, 72, 74, 5, 9, 4, 8, 73, 71, 70, 15, 10, 68,
   11, 21, 18, 60, 13, 62, 20, 67, 17, 63, 57, 59, 23, 58, 42, 36, 29, 24,
   22, 52, 46, 39, 31, 25, 51, 34, 30, 26, 55, 41, 38, 54, 56, 48, 45, 33,
   27, 43, 28, 53]

def nueve : Nat := 5718005257251626836474083034711522676016270643646538183182445325650861300462581
def hasta77 : Nat := 57314551702536261760241174374335026164160206716265437340272453156500673012612

/-- Se borra la marca de la posición indicada y se conservan las demás. -/
def borrados : List (Nat × Nat) :=
  [(1, 1124365272455646706704013357371522606316200645646511733472435145650467220766237),
   (7, 5753472101455646236703047537221532616416300674606532172117425345650164204067235),
   (12, 5147105510277636536122343144754502616716030625636500721417445045653261273360021),
   (14, 5221065053754126436407033754241522606716300623676571137142405215650064342766323),
   (16, 5213425670553603316147302447211572636216040621606507334772445215653760102166375),
   (19, 5202345654750626114314303447271522676316010623606542703732435175651460042161325),
   (32, 5034115671054656206233752337441742606216010625636514733472575125650461370362747),
   (35, 5224735003554676476411033702132521526706440635646511377010225345657260234764115),
   (37, 5274105650253626436147140307713522612246003645676500177314215235652360732764501),
   (40, 5404315711454626706721173354300542646310027617636571153431245275654067002367530),
   (44, 5041255702350646106724471123532577636016010422646537501237325175654063024467310),
   (47, 5347065330757616426711473244502551646136770632716523502113445375654462004667220),
   (49, 5724315627554606316371104072133542676236070645642500137421235475653367110267203),
   (50, 5077315041557636746204131032023544676526770615616300432241535275653461721164403),
   (61, 5024135300154676426071335725722501646736040617636547112540227035657763103364221),
   (64, 5211045750753626346304412017471522676206133605646531474172205234655161332466500),
   (65, 5100215412157606706343772443231532606216300671676544024372045725351367237066511),
   (66, 5213715402254656036423017734741532616716300627606531127572445345600263130761271),
   (69, 5247305022451676016473302334741542606216010627636517203742125145653074037163264),
   (75, 5241065233454626706103077137541522646216300671676512732723465125650064337150035)]

set_option maxHeartbeats 6000000

theorem cantidad :
    (patron.map Prod.fst).Nodup ∧ patron.length = 20 ∧ Datos 78 patron ∧
    (patron.map Prod.snd).count 5 = 8 ∧ (patron.map Prod.snd).count 6 = 12 := by
  unfold Datos
  decide +kernel

theorem suficiente : Admite 79 9 patron := aplicar (w:=nueve) (by decide +kernel)

theorem anterior : Admite 77 8 patron := aplicar (w:=hasta77) (by decide +kernel)

theorem cubre : Cubiertos 79 8 patron borrados := by decide +kernel

theorem propio {q : Patron} (sub : ∀ t ∈ q, t ∈ patron)
    (falta : ∃ t ∈ patron, ∀ u ∈ q, u.1 ≠ t.1) : Admite 79 8 q :=
  subpatron cubre sub falta

def instancia := formula 78 patron visitas

theorem imposible (acciones : Array LRAT.IntAction) (h : LRAT.check acciones instancia = true) :
    ¬Admite 78 8 patron :=
  exclusion (by decide) cantidad.2.2.1 (xs:=visitas) (by decide +kernel) acciones h

theorem nueveNecesarios (acciones : Array LRAT.IntAction) (h : LRAT.check acciones instancia = true)
    (n k : Nat) (ha : 78 ≤ n) (hb : n ≤ 79) : Admite n k patron ↔ 9 ≤ k :=
  minimo (imposible acciones h) suficiente n k ha hb

theorem frontera (acciones : Array LRAT.IntAction) (h : LRAT.check acciones instancia = true)
    (n : Nat) (_ : 75 ≤ n) : Admite n 8 patron ↔ n ≤ 77 := by
  constructor
  · intro hd
    by_cases hn : n ≤ 77
    · exact hn
    · exact False.elim (imposible acciones h (reducir hd (by omega) (by omega) (fun _ t => t)))
  · intro hn
    exact reducir anterior hn (by omega) (fun _ t => t)

def recorte := visitas.filter (· ≤ 75)
def segunda := sinUna 75 patron recorte

theorem sieteImposibles (acciones : Array LRAT.IntAction) (h : LRAT.check acciones segunda = true)
    (i : Nat) : ¬Admite 75 7 (sin patron i) :=
  exclusionParcial (by decide) (p:=patron) (by unfold Datos; decide +kernel)
    (xs:=recorte) (by decide +kernel) acciones h i

theorem ochoConUnaMenos (acciones : Array LRAT.IntAction) (h : LRAT.check acciones segunda = true)
    (t : Nat × Nat) (ht : t ∈ patron) (n k : Nat) (ha : 75 ≤ n) (hb : n ≤ 79) :
    Admite n k (sin patron t.1) ↔ 8 ≤ k := by
  obtain ⟨_,_,_,ce⟩ := cubre t ht
  constructor
  · intro ok
    by_cases hk : 8 ≤ k
    · exact hk
    · exact False.elim (sieteImposibles acciones h t.1
        (reducir ok ha (by omega) (fun _ x => x)))
  · intro hk
    exact reducir (aplicar ce) hb hk (fun _ x => x)

theorem ochoIniciales (acciones : Array LRAT.IntAction) (h : LRAT.check acciones segunda = true)
    (n k : Nat) (ha : 75 ≤ n) (hb : n ≤ 77) : Admite n k patron ↔ 8 ≤ k := by
  constructor
  · intro ok
    by_cases hk : 8 ≤ k
    · exact hk
    · exact False.elim (sieteImposibles acciones h 1
        (reducir ok ha (by omega) (fun _ x => (List.mem_filter.mp x).1)))
  · intro hk
    exact reducir anterior hb hk (fun _ x => x)

#print axioms sieteImposibles
#print axioms ochoConUnaMenos
#print axioms ochoIniciales
#print axioms cantidad
#print axioms suficiente
#print axioms anterior
#print axioms cubre
#print axioms propio
#print axioms imposible
#print axioms nueveNecesarios
#print axioms frontera

end Erdos160.Prescripcion.Veinte
