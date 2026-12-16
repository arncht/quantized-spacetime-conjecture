# QSC – részletek

[← Vissza a bemutatóhoz](../README.hu.md) · [English version](en/details.md)

Ez a fájl azoknak szól, akiket a pontos feltevések, képletek és mért értékek is érdekelnek. A közérthető bemutató a [README](../README.hu.md), a teljes levezetések a [`szamitasok.md`](szamitasok.md), a számoló programok a [`scripts/`](../scripts/) mappában vannak.

## Alapfeltevések

| Jel | Feltevés |
| --- | --- |
| A1 | A tér hézagmentes, rugalmas, deformálható térkvantumokból áll. Az anyagmentes tér a **Vákuum II**. |
| A2 | Minden kvantumnak van térfogata, alakja (összenyomás, nyírás, csavarodás) és hőmérséklete. |
| A3 | Az anyag kiszorítja és deformálja a kvantumokat: a test közelében összenyomottabbak. |
| A4 | A gravitáció csak az összenyomódásból ered: minden, ami a kvantumokon halad, a deformációt követi. |
| A5 | A fundamentális idő a gerjesztés-átadás üteme. Ez az összenyomott kvantumokban lassabb. |
| A6 | A kvantumok mérete fordítottan arányos a hőmérsékletükkel, és a hőjüket a növekedésükre fordítják. |
| A7 | A fény a kvantumok saját elfordulásának hulláma; a gravitációs hullám a nyíródásuké. |
| A8 | A gravitációs hullám a deformáció továbbterjedése; a forgó test nyírja és csavarja a kvantumokat. |
| A9 | Az anyagi struktúrák nem követik a kvantumok növekedését. |
| A10 | Az anyag a kvantumközeg stabil, összenyomott és elcsavart **csomója**. |
| A11 | A kvantumok szabadon elfordulhatnak, semmi nem téríti vissza őket: energiájuk csak a forgás örvényességétől függ, magától az elfordulástól nem. |
| A12 | A közeg tehetetlensége a saját rugalmas energiájából jön (ρ = μ/c²). |
| A13 | A térkvantum forgása (perdülete) csak ħ egységekben változhat. *(Vizsgálandó: az E = hf ebből még nincs levezetve.)* |

A kvantumok pontos alakja, abszolút mérete és rugalmassági állandói szándékosan nyitottak. Az ábrák szemléltetések, nem a kvantumok valódi geometriái.

## Képletek az ábrákhoz

A README [ábráihoz](../README.hu.md#képekben-tipikus-helyzetek) tartozó összefüggések. Itt r a területi sugár, u = 1 − 2GM/(c²r), ℓ a kvantum mérete.

| Ábra | Összefüggés | Megjegyzés | Levezetés |
| --- | --- | --- | --- |
| 1. Üres tér (Vákuum II) | ℓ₀ ≥ ~1,1·10⁻²³ m | A6, A10 és ℓ_min = Planck-hossz esetén | [5.3](szamitasok.md#53-kvantumméret-a-múltban-az-alsó-korlát) |
| 2. Nyugalomban lévő test | ℓ/ℓ∞ = √u sugárirányban, érintőirányban változatlan | feltevés (Schwarzschild-metrika) | [1.1](szamitasok.md#11-a-metrika) |
| 3. Forgó test | elcsavarodás ∝ 1/r³ | Lense–Thirring-precesszió (frame dragging); Gravity Probe B: 37,2 ± 7,2 mas/év | [3.](szamitasok.md#3-gravitációs-hullámok-és-forgás) |
| 4. Miért esik a kő? | g = −(c²/2)·∇u, nagysága GM/r² | vöröseltolódással súlyozott gyorsulás; a helyi érték GM/(r²√u) | [1.1](szamitasok.md#11-a-metrika) |
| 5. Fény egy test mellett | távolról mért sebesség = méret × ütem ≈ c·(1 − 2GM/(c²r)) | izotróp leírás, gyenge tér; a Nap szélén 1,751″ | [2.](szamitasok.md#2-fény) |
| 6. Gravitációs hullám | a mért + és × polarizáció spin-2, a közeg nyírási hulláma spin-1 | **ütközik**; az összenyomási hullám hiánya feltevés | [9.2](szamitasok.md#92-két-keresztirányú-hullám) |
| 7. Miért hűl a tér? | dU = −P·dV, U = aT⁴V, P = U/3V ⇒ T·ℓ = állandó | adiabatikus, sugárzásszerű hő (feltevés) | [4.](szamitasok.md#4-termodinamika) |
| 8. Kozmikus tágulás | óraütem-különbség ~35% | a Timescape-modellből átvéve | [5.2](szamitasok.md#52-az-univerzum-kora-falaküregek-kép) |
| 9. Fekete lyuk | u_min = (ℓ_min/ℓ∞)² ≤ 2,3·10⁻²⁴; visszhang ≥ 0,011–0,15 s (10–142 naptömeg) | nem forgó test; a horizont hiánya feltevés, a Schwarzschild-metrika megengedné az átlépést | [6.](szamitasok.md#6-fekete-lyukak) |
| 10. Anyag és antianyag | E = mc²; töltés = a csavarodások (előjeles) száma | a csomók csatolása az elektromágneses térhez (Gauss-törvény) nincs kidolgozva | [9.4](szamitasok.md#94-a-maxwell-egyenletek) |
| 11. Távoli jövő | terjedés feltétele: λ₀ > πℓ | a legegyszerűbb rácsra, szemléltetésül; a párolgás a horizont nélküli változatra nincs kiszámolva | [7.](szamitasok.md#7-távoli-jövő) |
| 12. Fény és elektromágnesesség | **E** ∝ −∂**φ**/∂t, **B** ∝ ∇×**φ**; körkörösen poláros hullámra energia/perdület = ω | **φ** a kvantumok elfordulása; foton tömege 0 (A11), azonos hullámsebesség (A12); az általános E = hf nincs levezetve | [9.3–9.6](szamitasok.md#9-fény-és-elektromágnesesség) |

## Mit magyaráz meg?

A mai fizikában az alábbiak közül sok külön alapfeltevés. A QSC mindet ugyanarra a közegre próbálja visszavezetni. A táblázat a javasolt magyarázatokat és a mögöttük álló feltevéseket mutatja, nem kész bizonyításokat:

| Jelenség | A QSC magyarázata | Alaptétel |
| --- | --- | --- |
| Newton-féle vonzás és a Naprendszer relativisztikus tesztjei | a gerjesztés-átadás lassul az összenyomott kvantumokban | A4, A5, valamint a feltételezett u(r) |
| Minden test egyformán esik | minden anyag ugyanannak a közegnek a csomója; az azonos csatolást még meg kell mutatni | A10 |
| A háttérsugárzás hűlése | a kvantumok hőjüket a növekedésükre fordítják | A6 |
| Hova megy a fény energiája a vöröseltolódásnál | a fény munkát végez a növekvő kvantumokon; hogy a közeg ezt hogyan veszi fel, az nyitott | A6 |
| Gyorsuló tágulás sötét energia nélkül | a falakban lassabb az óra, mint az üregekben | A5, A9 |
| A vákuumenergia nem gravitál | egyenletes, ezért nem sűrít; a tágulásra gyakorolt hatása nyitott | A4 |
| A gravitációs hullámnak nincs összenyomási polarizációja | a közeg dinamikusan összenyomhatatlan (feltevés) | A8 |
| A fény spin-1 | a kvantumok elfordulása vektor | A7 |
| A gravitációs hullám spin-2 | **nincs magyarázat**, nyitott probléma | — |
| Maxwell-egyenletek vákuumban | a kvantumok forgási hulláma | A7, A11 |
| A foton tömege nulla, a puszta mechanikai forgás nem kelt mágneses teret | a kvantumok szabadon elfordulhatnak | A11 |
| A fény és a gravitációs hullám pontosan egyforma gyors | a tehetetlenség a rugalmas energiából jön | A12 |
| A fény adagokban jön (E = hf) | **nincs levezetve**; feltételes kapcsolat a kvantumok ħ egységű forgásával | A13 |
| A töltés egész szám | a csavarodások száma egész | A10 |
| Fekete lyuk információvesztés nélkül | a horizontot semmi nem lépi át (feltevés) | — |

## Jóslatok és mérések

| Mennyiség | QSC jóslata | Standard / mért | Viszony |
| --- | --- | --- | --- |
| Merkúr perihélium-elfordulása | 42,98″/évszázad | 42,98 ± 0,04″ | egyezik |
| Fényelhajlás a Nap szélén | 1,751″ | 1,75″ | egyezik |
| Shapiro-késés (γ) | 1 | 1 ± 2·10⁻⁵ | egyezik |
| Geodetikus precesszió (Gravity Probe B) | 6606 mas/év | 6602 ± 18 | egyezik |
| Frame dragging (Gravity Probe B) | ~39 mas/év | 37,2 ± 7,2 | egyezik, feltétellel |
| Gravitációs hullám sebessége | c (A12) | c (10⁻¹⁵) | egyezik |
| Gravitációs hullám polarizációja | a leírt közegben vektoros (spin-1) | tenzoros (+ és ×) | **ütközik**, nyitott |
| A fény és a gravitációs hullám sebessége | pontosan azonos (A12) | 10⁻¹⁵-en belül azonos | egyezik |
| Foton tömege | 0 (A11) | < 10⁻¹⁸ eV | egyezik |
| Puszta mechanikai forgásból, áramok nélkül keltett mágneses tér | nincs (A11) | nem ismert ilyen hatás | egyezik |
| Fényadag energiája | ħω, ha a körkörösen poláros hullám perdülete ħ-sal változik | E = hf | feltételes, nyitott |
| Vákuumenergia gravitációs hatása | nincs (feltevés) | ~10¹²³-szor kisebb a jósoltnál | nyitott, tágulási egyenlet kell hozzá |
| Mágneses monopólus | nyitott, hogy a közeg megengedi-e | nem találták | nyitott |
| Háttérsugárzás hűlése | T ∝ (1+z) | T ∝ (1+z) | egyezik |
| Az univerzum kora (falakban) | 13–15 milliárd év | 13,8 milliárd év | egyezik |
| Az univerzum kora (tér átlaga) | 17–19 milliárd év | egyetlen kor | új jóslat |
| Sötét energia | 0% | 69% | eltér |
| Óraütem-különbség falak és üregek között | ~35% | ~10⁻⁵ | új jóslat |
| Térkvantum mérete ma | ≥ ~10⁻²³ m (A6, A10, ℓ_min = Planck-hossz) | folytonos tér | feltételes; a felső határ csak nagyságrendi (~10⁻²¹ m) |
| A nagy energiájú fény késése | nyitott, mert a terjedési törvény hiányzik | nem találták; η·ℓ₀² ≲ 1,4·10⁻⁵⁵ m² | összefér, ha η ≲ 10⁻⁹; magyarázat kell hozzá |
| Fekete lyuk horizontja | nincs átlépés, az információ megmarad | átlépés | elvi eltérés |
| Gravitációshullám-visszhang (10–142 naptömeg) | ≥ 0,011–0,15 s, ha ℓ_min a Planck-hossz | nincs megerősített | tesztelhető |

Az első négy sor a feltételezett Schwarzschild-metrikából következik, ezért nem különbözteti meg a QSC-t az általános relativitáselmélettől. A falakban mért és a térre átlagolt kor, valamint az óraütem-különbség a Timescape-modell eredménye.

A mért értékek egy részét forrásból még ellenőrizni kell; lásd a [`szamitasok.md`](szamitasok.md) végét.

## Szakmai nyitott kérdések

A README [nyitott kérdéseinek](../README.hu.md#nyitott-kérdések) szakmai párja, azonos számozással.

### A legsürgetőbbek

**1. Miért nyújtja és lapítja a teret a gravitációs hullám, ahelyett hogy oldalra rázná?**\
A közegnek most elmozdulása és elfordulása van, mindkettő vektor, ezért a hullámai legfeljebb spin-1 jellegűek. A mért spin-2 polarizációhoz valószínűleg egy további, tenzor jellegű szabadsági fok kell (például a kvantumok saját alakja, A2), saját mozgásegyenlettel. [Számítások, 9.2](szamitasok.md#92-két-keresztirányú-hullám)

**2. Ha a tér szemcsés, miért nem késik a legnagyobb energiájú fény?**\
Hogyan csatolódnak egymáshoz a kvantumok, és miért teljesül négyzetes késésnél η ≲ 10⁻⁹, ha ℓ₀ ≥ ~10⁻²³ m? Van-e szimmetria, amely kioltja a négyzetes tagot? Ha nincs, az ℓ ∝ 1/T szabályt (A6), a legkisebb méretet vagy az A10-et kell módosítani. [Számítások, 2.](szamitasok.md#2-fény) és [5.3](szamitasok.md#53-kvantumméret-a-múltban-az-alsó-korlát)

**3. Miért éppen úgy nyomódik össze a tér egy bolygó körül, ahogy kell?**\
Milyen mozgásegyenletből következik az u = 1 − 2GM/(c²r) szabály és vele a Schwarzschild-metrika? Mi hozza létre az 1/r-es lecsengést? A közönséges rugalmas kiszorítás nem adja meg; egy, a tömeggel arányos állandósult energiacsere első rendben igen, de a legegyszerűbb alakja a Merkúrra csak 21,5″/évszázadot ad a mért 43″ helyett. [Számítások, 1.3](szamitasok.md#13-honnan-jön-az-1r)

**4. Hogyan lehet a tér egyszerre összenyomható és összenyomhatatlan?**\
Statikusan a közeg összenyomódik (A3, A4), dinamikusan viszont összenyomhatatlannak tesszük fel (ν → 1/2). Ekkor c_L → ∞, és a nyomás azonnal terjed, ami a relativitással is ütközhet. [Számítások, 3.](szamitasok.md#3-gravitációs-hullámok-és-forgás)

### A fényről és az anyagról

**5. Ha a fény hullám, miért érkezik mégis adagokban?**\
Hogyan lesz a térkvantumok ħ egységű perdületéből (A13) az egész hullám E = hf adagossága és az egyfotonos statisztika? Miért éppen ħ az egység, és miért ugyanaz minden részecskére? [Számítások, 9.6](szamitasok.md#96-a13-és-az-e--hf-feltételes-kapcsolat)

**6. Miért esik minden ugyanúgy, a tolltól a bolygóig?**\
Miért egyezik minden csomó tehetetlen és súlyos tömege (ekvivalencia-elv)? A közös közegből ez önmagában nem következik, a csatolás egyformaságát le kell vezetni.

**7. Milyen csomók lehetnek tartósak, és ezek-e az ismert részecskék?**\
Milyen csomótípusok stabilak a közeg mozgásegyenletei szerint, és megfelelnek-e a mért részecskecsaládoknak, tömegeknek és töltéseknek?

**8. Hogyan kelt egy töltött csomó elektromos teret?**\
Hogyan csatolódnak a csomók a **φ** mezőhöz (Gauss-törvény, a töltött anyag mozgása)? Mi felel meg a Φ skalárpotenciálnak? Levezethető-e a töltés kvantáltsága a csomók topológiájából? [Számítások, 9.3–9.4](szamitasok.md#94-a-maxwell-egyenletek)

**9. Miért ugyanolyan gyors a fény és a gravitációs hullám?**\
Miből következik a ρ = μ/c² és a ρj = γ/c² összefüggés (A12)? Miért terjed mindkét hullám ugyanabban a metrikában, vagyis miért egyforma az elhajlásuk és a Shapiro-késésük? [Számítások, 9.5](szamitasok.md#95-a12-egyforma-sebesség)

**10. Létezhet-e magányos mágneses pólus?**\
Ad-e a kvantumok elfordulása olyan kompakt U(1) elméletet, amelyben van véges energiájú monopólus? Pusztán a 360°-os periodicitásból ez nem következik. [Számítások, 9.7](szamitasok.md#97-következmények)

### A világegyetemről

**11. Tényleg a kvantumok okozzák, hogy a galaxisok vidékén lassabban jár az óra, mint az üres térségekben?**\
Levezethető-e a közeg viselkedéséből a Timescape-modell, és benne a falak és üregek közötti kb. 35%-os óraütem-különbség? [Számítások, 5.1–5.2](szamitasok.md#5-kozmológia)

**12. Ha a kvantumok nőnek, miért nem változnak a természeti állandók?**\
A kvantumok nőnek, az anyag nem (A9), mégis a finomszerkezeti állandó a kvazárok és az Oklo-reaktor alapján legalább milliomodnyi pontossággal, G pedig évi kb. 10⁻¹²-nél kisebb eltéréssel állandó. Milyen mechanizmus biztosítja ezt?

**13. Hova kerül az energia, amelyet a fény a tágulás közben elveszít?**\
Melyik energiatag nő dU = +P_fény·dV-vel? A kvantumok saját hője nem lehet, mert A6 szerint az is csökken. A rugalmas vagy mozgási energiához a tágulás mozgásegyenlete kell. [Számítások, 4.](szamitasok.md#4-termodinamika)

**14. Miért nem hat az üres tér óriási energiája a tágulásra?**\
Miért nem hat az egyenletes vákuumenergia a kvantumok növekedésére? Ehhez is a tágulás mozgásegyenlete hiányzik. [Számítások, 10.](szamitasok.md#10-vákuumenergia)

**15. Miért éppen ötször annyi a sötét anyag, mint a közönséges?**\
Levezethető-e az 5,4-es arány a csomók keletkezéséből, illetve az a₀ ≈ cH₀/2π gyorsulási küszöb a kvantumok növekedéséből? [Számítások, 8.](szamitasok.md#8-sötét-anyag)

### A szélsőségekről

**16. Mi állítja meg a fekete lyukba zuhanó anyagot a határon, és stabil marad-e így?**\
Milyen dinamika zárja le a Schwarzschild-metrikát egy r₀ > r_s felszínnél, stabil-e az így kapott objektum, és mennyire veri vissza a hullámokat? [Számítások, 6.](szamitasok.md#6-fekete-lyukak)

**17. Sugároz-e egy ilyen „határ nélküli” fekete lyuk?**\
Van-e Hawking-szerű sugárzás horizont nélkül, és ha igen, milyen hőmérsékleten és ütemben? [Számítások, 7.](szamitasok.md#7-távoli-jövő)

**18. Születtek-e gravitációs hullámok, amikor a kvantumok megjelentek?**\
Keletkezett-e gravitációshullám-háttér a kvantumok megjelenésekor, milyen spektrummal, és megkülönböztethető-e az inflációs B-módusoktól?

### A nagy kérdés

**19. Meg tudja-e magyarázni a QSC a kvantumvilág furcsaságait?**\
Hogyan adódik a közegből a szuperpozíció, a mérés és az összefonódás? A Bell-tétel szerint egy tisztán lokális, klasszikus közeg a szokásos feltevések mellett nem adhatja vissza a Bell-egyenlőtlenségek mért sértését, tehát ehhez új elem kell.

## Reprodukálás

```bash
pip install mpmath numpy scipy pandas sympy
python scripts/gravitacio.py          # Merkúr-perihélium, fényelhajlás, gyorsulások
python scripts/fekete_lyuk.py         # fénykijutás, halványodás, visszhangok
python scripts/kvantummeret.py        # a kvantumméret korlátai és a belőlük adódó számok
python scripts/szupernova.py <út>     # Pantheon+ illesztések (lásd scripts/README.md)
python scripts/elektromagnesesseg.py  # fény mint forgási hullám, Maxwell, energia/perdület
python scripts/abrak.py               # az ábrák újragenerálása
python scripts/abrak_en.py            # az ábrák angol változata
```
