# Kvantált téridő-sejtés (QSC)

**Quantized Spacetime Conjecture** · Lovas Arnold · 2026. december · [English version](README.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25231906.svg)](https://doi.org/10.5281/zenodo.25231906)

> A tér nem passzív háttér, hanem véges méretű, rugalmas, deformálható térkvantumok hézagmentes közege. A gravitáció, a fény, az anyag és a kozmikus tágulás ennek az egyetlen közegnek a viselkedéséből következik.

Ez egy **sejtés**, nem bizonyított elmélet. Ez a repó leírja az alapfeltevéseket, ábrákkal bemutatja a tipikus fizikai helyzeteket, és tartalmazza azokat a számításokat, amelyekkel a sejtés jóslatait a mai mérésekkel össze lehet vetni. A számítások kódja a [`scripts/`](scripts/) mappában van, a részletes levezetések a [`docs/szamitasok.md`](docs/szamitasok.md) fájlban, a sejtés 2019 óta tartó fejlődése a [`docs/fejlodes.md`](docs/fejlodes.md) fájlban.

## A szerzőről

Nem vagyok fizikus, és nincs fizikai végzettségem. A sejtés ötletelésen, logikai gondolkodáson és következtetéseken alapul: hét éve próbálom egy olyan képpé összerakni, amely a lehető legtöbb jelenségre választ ad. A számításokat mesterséges intelligencia segítségével végeztem, ezért hibák lehetnek bennük.

Abban a reményben teszem közzé, hogy valakinek, aki ért hozzá, megtetszik, és továbbviszi, kijavítja vagy megcáfolja. Mindhárom eredménynek örülnék.

## Ars poetica

Meggyőződésem, hogy a világ megfigyelhető komplexitása mögött egyszerű, fundamentális összefüggések húzódhatnak meg. Ezek számtalanszor ismétlődő alkalmazása és kölcsönhatása olyan összetett struktúrákat hozhat létre, amelyekben az eredeti szabályok egyszerűsége már nehezen felismerhető.

Programozóként a természet megismerését egyfajta visszafejtési (reverse engineering) feladatként közelítem meg. A megfigyelhető jelenségekből kiindulva azokat az egyszerű, közös mechanizmusokat keresem, amelyekből a világ jelenlegi működése levezethető lehet.

A QSC célja ezért nem újabb, egymástól független fizikai törvények megalkotása, hanem annak vizsgálata, hogy a tér, az idő, az anyag és kölcsönhatásaik visszavezethetők-e egyetlen fundamentális struktúrára és néhány egyszerű működési szabályra.

A projekt nem egy kész fizikai elmélet, hanem e gondolat mentén végzett nyílt, folyamatosan fejlődő vizsgálódás.

## Röviden

- A QSC a Naprendszer összes gravitációs tesztjét pontosan visszaadja: a Merkúr perihéliumát (42,98″/évszázad), a fényelhajlást (1,751″) és a Shapiro-késést.
- A gyorsuló tágulásra sötét energia nélkül ad magyarázatot: az anyagban gazdag régiókban (falak) lassabbak az órák, mint az üregekben. A 1580 Pantheon+ szupernóván ez Δχ² = 6,3-mal marad el a standard modelltől.
- A fény és a gravitációs hullám ugyanannak a közegnek két rezgési módja. A kvantumok forgásából a Maxwell-egyenletek és az E = hf összefüggés is levezethető.
- Több új, a standard modellben nem szereplő jóslatot ad, és egyik számítás sem ütközik mért értékkel.

## Kétféle olvasat

- **Ha a gondolat érdekel:** az [Ismert fogalmak a QSC szemével](#ismert-fogalmak-a-qsc-szemével) és a [Tesztelhető jóslatok](#tesztelhető-jóslatok) rész képletek nélkül, ismeretterjesztő szinten mutatja be a sejtést.
- **Ha a számok is érdekelnek:** a [Részletesen](#részletesen-számok-és-levezetések) rész az alapfeltevésektől az ábrás tipikus helyzeteken át a mért értékekkel való összevetésig tart. A teljes levezetések a [`docs/szamitasok.md`](docs/szamitasok.md) fájlban, a számoló programok a [`scripts/`](scripts/) mappában vannak.

## Mit jelent itt a kvantum?

A QSC-ben a kvantum a tér elemi szerkezeti egységét jelenti. A sejtés alapja, hogy a tér nem folytonos, hanem diszkrét egységekből áll. Ezek nem a térben elhelyezkedő részecskék, hanem magának a térnek az alkotóelemei.

A kvantáltság tehát a tér szerkezetére vonatkozik, nem kvantummechanikai előfeltevésre. A távlati cél annak vizsgálata, hogy a kvantummechanika és a makroszkopikus fizika visszavezethető-e ugyanazon egyszerű fizikai elvekre.

## Ismert fogalmak a QSC szemével

Ez a rész az ismeretterjesztésből ismert fogalmakon mutatja meg, miben gondolkodik másképp a QSC. Minden pontnál ott van, mit mond a mai fizika, és mit a QSC. A képletek és a levezetések lejjebb és a [`docs/`](docs/) mappában vannak.

**Tér és téridő.** *Mai fizika:* az általános relativitáselmélet szerint a téridő folytonos, és a tömeg meggörbíti. *QSC:* a tér apró, hézag nélkül illeszkedő, rugalmas térkvantumokból áll. A „görbület” ezek összenyomódása: a tömeg közelében a kvantumok kisebbek, és lassabb bennük a rezgésátadás. Ugyanazokat a számokat adja, mint Einstein elmélete (a Merkúr pályája, a fényelhajlás), csak szemléletes képpel.

**Anyag és tömeg.** *Mai fizika:* az anyag elemi részecskékből áll, amelyek a térben mozognak. *QSC:* az anyag a tér csomója, vagyis sűrűn összenyomott, összecsavarodott kvantumok. Ezért esik minden test egyformán (ekvivalencia-elv): mindegyik ugyanabból a közegből van. Az E = mc² a csomóban tárolt deformációs energia.

**Idő és időlassulás.** *Mai fizika:* az idő a téridő része, erős gravitációban lassabban telik. *QSC:* az idő az az ütem, ahogy a kvantumok egymásnak továbbadják a rezgést. Összenyomott kvantumokban ez lassabb. Ez a gravitációs időlassulás, amelyet a GPS-műholdak óráinál naponta korrigálni kell.

**Gravitáció.** *Mai fizika:* Einsteinnél a testek a görbült téridőben a „legegyenesebb” pályán mozognak. *QSC:* egy test belsejében folyamatos rezgés zajlik. A nagy tömeg felőli oldalán ez lassabb, ezért a test arra fordul, ahogy a fény is a lassabb közeg felé törik. Ebből pontosan kijön Newton törvénye.

**A fény: hullám vagy részecske?** *Mai fizika:* a fény kettős természetű: interferál, mint egy hullám, de adagokban, fotonokban nyelődik el (fotoeffektus). *QSC:* **a fény tisztán hullám**, a térkvantumok saját elfordulásának hulláma. A részecskeszerű viselkedés nem a fényé, hanem a téré: egy térkvantum forgása csak ħ (Planck-állandó) egységekben változhat, ezért a fény energiája is csak E = hf adagokban adható át. A Planck-állandó így fizikai jelentést kap: egy térkvantum legkisebb forgásegysége.

**Elektromágnesesség.** *Mai fizika:* az elektromos és a mágneses tér önálló mező, a Maxwell-egyenletek írják le. *QSC:* mindkettő a kvantumok forgása. Az elektromos tér a forgás sebessége, a mágneses tér a forgás örvénye. Ebből matematikailag pontosan kijönnek a Maxwell-egyenletek; egy forgásra rugalmas közegre ezt James MacCullagh már 1839-ben megmutatta.

**Gravitációs hullámok.** *Mai fizika:* a téridő fodrozódása, amelyet 2015 óta mér a LIGO. *QSC:* ugyanabban a közegben futó nyírási hullám, a kvantumok váltakozva nyúlnak és lapulnak. Mivel a fényt és a gravitációs hullámot ugyanaz a közeg viszi, pontosan ugyanolyan gyorsak. Ezt 2017-ben egy neutroncsillag-ütközésnél meg is mérték.

**Tágulás és sötét energia.** *Mai fizika:* a világegyetem tágulása gyorsul, ezt egy ismeretlen sötét energia okozza, amely a világegyetem kb. 69%-a. *QSC:* a kvantumok lassan nőnek és hűlnek, a számuk nem változik. Sötét energia nincs: a gyorsulás látszat, mert az anyagban gazdag régiókban lassabban jár az óra, mint az üres térségekben (ez a Timescape-modell gondolata).

**Vöröseltolódás.** *Mai fizika:* a távoli galaxisok fénye a tágulás miatt megnyúlik. Hogy hova lesz az energiája, az kényes kérdés. *QSC:* a fény a kvantumokkal együtt nyúlik, és az energiája nem vész el: munkát végez a növekvő kvantumokon.

**Vákuumenergia.** *Mai fizika:* a kvantumelmélet szerint az üres térnek óriási energiája van, amely kb. 10¹²³-szor erősebben gravitálna, mint amit látunk. Ez a fizika talán legrosszabb jóslata. *QSC:* a gravitáció az összenyomódás *különbségeit* követi. Az egyenletes vákuumenergia nem sűrít semmit, ezért nem gravitál.

**Fekete lyukak.** *Mai fizika:* az eseményhorizonton túlról semmi nem jut ki, középen szingularitás van, és a Hawking-sugárzás miatt felmerül, hogy az információ elvész. *QSC:* nincs átléphető horizont és nincs szingularitás. A kvantumok szinte nulla vastagságú rétegekké lapulnak, a fény kijut, csak extrém módon megnyúlik, az információ megmarad. Jóslat: összeolvadás után gravitációshullám-visszhangok.

**Sötét anyag.** *Mai fizika:* a galaxisok gyorsabban forognak, mint a látható anyag alapján kellene, ezt egy láthatatlan anyagnak tulajdonítják (kb. 27%). *QSC:* két lehetőség van. Vagy töltés (csavarodás) nélküli egyszerű csomók, amelyekkel a fény nem hat kölcsön. Vagy kvantumméret-hatás a galaxisok szélén, ahol a gravitáció már nagyon gyenge.

**Kvantumfizika és relativitáselmélet.** *Mai fizika:* a két elmélet nem egyeztethető össze, ez a kvantumgravitáció nyitott problémája. *QSC:* mindkettő ugyanannak a közegnek a viselkedése. A gravitáció a kvantumok összenyomódása, a fény és az elektromágnesesség a forgásuk, az adagosság a forgás egységéből jön. A szuperpozíció és az összefonódás magyarázata még hiányzik.

## Tesztelhető jóslatok

Minden pontnál ott van, mit vár a mai fizika, mit a QSC, és milyen méréssel lehet eldönteni.

**1. A proton soha nem bomlik el.** *Mai fizika:* a nagy egyesített elméletek szerint a proton rendkívül hosszú idő, legalább 10³⁴ év alatt elbomlik. A japán Super-Kamiokande eddig egyet sem látott. *QSC:* a proton csomó, amelyet csak egy antiproton tud kioldani, ezért magától soha nem bomlik el. *Ellenőrzés:* a készülő, sokkal nagyobb Hyper-Kamiokande. Ha protonbomlást lát, a QSC-nek ez a része megdől.

**2. Az antianyag pontosan ugyanúgy esik, mint az anyag.** *Mai fizika:* Einstein elmélete is ezt várja; a CERN ALPHA-g kísérlete 2023-ban kimutatta, hogy az antihidrogén lefelé esik. *QSC:* az antianyag ugyanannak a közegnek a tükörképi csavarodású csomója, ezért pontosan ugyanúgy kell esnie. *Ellenőrzés:* a pontosabb ALPHA-g, AEgIS és GBAR mérések. Ez nem különbözteti meg a két elméletet, de bármilyen eltérés a QSC-t cáfolná.

**3. A Hubble-állandó függ attól, merre nézünk.** *Mai fizika:* a tágulás mai ütemére a közeli csillagokból kb. 73, a háttérsugárzásból kb. 67 km/s/Mpc jön ki. Ez a „Hubble-feszültség”, amire nincs elfogadott magyarázat. *QSC:* ahol a fény sok üres térségen halad át, ott gyorsabbnak tűnik a tágulás, ezért a mért érték a látóirány környezetétől függ. *Ellenőrzés:* a különböző irányokban és környezetben mért Hubble-állandók összevetése.

**4. Gravitációshullám-visszhangok fekete lyukak összeolvadása után.** *Mai fizika:* az összeolvadás után a jel simán lecseng, utána nincs semmi. *QSC:* ha a kvantumoknak van legkisebb mérete, a fekete lyuk felszíne részben visszaveri a hullámot, és csillagtömegű fekete lyukaknál 0,04–0,5 másodperc múlva gyenge visszhangok jönnek. *Ellenőrzés:* a LIGO–Virgo–KAGRA nyilvános adatai. Volt már ilyen bejelentés, de megerősítés még nincs.

**5. Nincs ősi gravitációshullám-háttér.** *Mai fizika:* a legelterjedtebb modell, az infláció szerint a legkorábbi pillanatokból gravitációs hullámok maradtak, amelyek a háttérsugárzás polarizációjában (B-módusok) látszanának. *QSC:* nincs szükség inflációra, és a kvantumok megjelenése előtti korból nem maradhatott ilyen háttér. *Ellenőrzés:* BICEP/Keck, Simons Observatory, LiteBIRD. Ha megtalálják az ősi B-módusokat, az komoly gond a QSC-nek.

**6. A legnagyobb energiájú fény egy kicsit lassabb.** *Mai fizika:* a fénysebesség minden energián pontosan ugyanakkora. *QSC:* a tér rácsszerkezete miatt a legrövidebb hullámú fény kicsit lassabb, és a késés az energia négyzetével nő. *Ellenőrzés:* távoli gammakitörések fotonjainak érkezési ideje (LHAASO, CTA). A mostani mérések szerint a kvantumok legfeljebb 4·10⁻²⁶ m-esek.

**7. A forgó Föld csavarása eltérhet Einsteintől.** *Mai fizika:* a forgó test magával húzza a téridőt (frame dragging), ennek mértéke pontosan meghatározott. *QSC:* ha a kvantumok nyírási és összenyomási tulajdonságai függetlenek, ez az arány kicsit eltérhet. *Ellenőrzés:* a LARES-2 műhold pontosabb mérései.

**8. A sötét anyag részecskéinek csak bizonyos tömegei lehetnek** (ha a sötét anyag csomókból áll). *Mai fizika:* a jelölt részecskék tömege széles tartományban bármekkora lehet. *QSC:* csak a stabil csomótípusoknak megfelelő, diszkrét tömegek lehetségesek. *Ellenőrzés:* XENONnT, LZ és más földalatti detektorok.

**9. A galaxisok gyorsulási küszöbe a kozmikus tágulással együtt változik** (ha a sötét anyag kvantumméret-hatás). *Mai fizika:* a galaxisok forgásában megfigyelhető egy jellegzetes gyorsulási küszöb, amely furcsa módon szinte pontosan megegyezik a tágulásból képzett értékkel. A standard modellben ez véletlen. *QSC:* nem véletlen, mert ugyanaz a közeg felel mindkettőért. Ezért régebben, amikor gyorsabb volt a tágulás, a küszöb is más volt. *Ellenőrzés:* nagyon távoli galaxisok forgási görbéi (JWST, ALMA).

**10. Léteznek mágneses monopólusok.** *Mai fizika:* minden mágnesnek két pólusa van; magányos északi vagy déli pólust még senki nem talált, bár több egyesített elmélet is jósolja. *QSC:* a kvantumok elfordulása 360° után visszatér önmagába. Az ilyen „körbeérő” forgásban a töltésnek kvantáltnak kell lennie, és léteznie kell magányos mágneses pólusnak is (egy csavarodási csomónak). *Ellenőrzés:* a CERN MoEDAL kísérlete és az IceCube.

**11. A fény és a gravitációs hullám ugyanúgy „érzi” a tér szemcsésségét.** *Mai fizika:* a kettő két különböző dolog, közös eltérést semmi nem jósol. *QSC:* mindkettő ugyanazon a rácson fut, ezért ha egyszer valamelyiknél kimérhető lesz a rács miatti késés, a másiknál ugyanazt a kvantumméretet kell adnia. *Ellenőrzés:* olyan események, amelyeket fényben és gravitációs hullámban is látunk, mint a 2017-es neutroncsillag-ütközés.

## Idővonal

```mermaid
timeline
    title A világegyetem a QSC szerint
    legkésőbb ~1 s : A térkvantumok megjelenése (ha ma ~4·10⁻²⁶ m-esek)
    ~3 perc : Könnyű elemek keletkezése
    ~380 ezer év : A háttérsugárzás felszabadul
    13–15 milliárd év : Ma (a falakban mért kor)
    ~410 milliárd év : A kvantumok elérik a proton méretét (legkorábban)
    ~750 milliárd év : A látható fény elnémul (legkorábban)
```

---

## Részletesen: számok és levezetések

Ez a rész azoknak szól, akiket a pontos feltevések, képletek és mért értékek is érdekelnek. Ettől ellenőrizhető a sejtés.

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
| A11 | A kvantumok súrlódás nélkül foroghatnak: energiájuk csak a forgás örvényességétől függ, magától az elfordulástól nem. |
| A12 | A közeg tehetetlensége a saját rugalmas energiájából jön (ρ = μ/c²). |
| A13 | A térkvantum forgása (perdülete) csak ħ egységekben változhat. |

A kvantumok pontos alakja, abszolút mérete és rugalmassági állandói szándékosan nyitottak. Az ábrák szemléltetések, nem a kvantumok valódi geometriái.

## Tipikus helyzetek

### 1. Anyagmentes tér (Vákuum II)

![Anyagmentes tér](abrak/01-vakuum.svg)

Egyensúlyi állapotú, hézag nélkül illeszkedő térkvantumok. A szabálytalan cellák azt jelzik, hogy nincs kitüntetett rácsirány. A kvantumok mai mérete a mérések szerint legfeljebb kb. 4·10⁻²⁶ m.

### 2. Nyugalomban lévő test

![Nyugalomban lévő test](abrak/02-nyugvo-test.svg)

Az anyag a közeg sűrű, csavart csomója. Körülötte a kvantumok a test felé lapulnak: sugárirányban egyre vékonyabb rétegek, oldalirányban változatlan szélesség. A sugárirányú méretarány:

$$\frac{\ell}{\ell_\infty}=1-\frac{2GM}{c^2r}$$

### 3. Forgó test

![Forgó test](abrak/03-forgo-test.svg)

A forgó test a környező kvantumokat elcsavarja. A csavarodás 1/r³ szerint gyengül, ami a Lense–Thirring-precesszió (frame dragging) távolságfüggése. A Gravity Probe B kb. 37 milliívmásodperc/év elfordulást mért.

### 4. Miért esik a kő?

![Miért esik a kő](abrak/04-eses.svg)

A kő belsejében folyamatos rezgés zajlik. A nagy test felé eső oldalon az összenyomott kvantumokban lassabb a gerjesztés-átadás, ezért a kő a lassabb oldal felé fordul, ahogy egy hullám a lassabb közeg felé hajlik. Ha az ütem a sugárirányú méretarány négyzetgyökével arányos, pontosan Newton törvénye jön ki:

$$\vec g=-\frac{c^2}{2}\nabla\ln u\quad\Rightarrow\quad g=\frac{GM}{r^2}$$

### 5. Fény egy test mellett

![Fény egy test mellett](abrak/05-feny-elhajlas.svg)

A fény sebessége a kvantumméret és az átadási ütem szorzata. A test közelében mindkettő kisebb, ezért a fény lassul, és a test felé hajlik. A Nap szélén ez 1,751″, pontosan a mért érték. Helyben mindig c-t mérünk, mert a vonalzó és az óra is ugyanannyit rövidül és lassul.

### 6. Gravitációs hullám

![Gravitációs hullám](abrak/06-gravitacios-hullam.svg)

Egy keringő pár nyírási hullámot kelt: a kvantumokat felváltva az egyik irányban nyújtja, a másikban lapítja (+ és × polarizáció). Az összenyomási („lélegző”) hullám nem terjedhet, mert az gyorsabb lenne a fénynél. A Vákuum II ezért dinamikusan összenyomhatatlan.

### 7. A tér termodinamikája

![A tér termodinamikája](abrak/07-termodinamika.svg)

A kvantum a saját hőjét a növekedésére fordítja. Ez adiabatikus folyamat, amelyből az ℓ ∝ 1/T szabály levezethető:

$$dU=-P\,dV\;\Rightarrow\;T\cdot\ell=\text{állandó}$$

### 8. Kozmikus tágulás

![Kozmikus tágulás](abrak/08-tagulas.svg)

A kvantumok száma nem változik, csak a méretük nő. Az anyag nem követi a növekedést, ezért az anyagban gazdag falakban lassabbak az órák, mint az üregekben. A mi óráinkkal ez gyorsuló tágulásnak látszik. Az univerzumnak így két kora van: a falakban mérve kb. 13–15, a tér átlagában kb. 17–19 milliárd év.

### 9. Fekete lyuk

![Fekete lyuk](abrak/09-fekete-lyuk.svg)

A kvantumok hagymahéjszerűen a felszínre lapulnak. A vastagságuk a nullához tart, de sosem nulla. A fény kijut, de annyira megnyúlik, hogy a fekete lyuk sötétnek látszik. Ha a kvantumoknak van legkisebb mérete, összeolvadás után gravitációshullám-visszhangok jelennek meg 0,04–0,5 s késéssel (csillagtömegű fekete lyukaknál).

### 10. Anyag és antianyag

![Anyag és antianyag](abrak/10-annihilacio.svg)

Az antianyag a tükörképi csavarodású csomó. Ha a kettő találkozik, kioldják egymást, és a tárolt deformációs energia (E = mc²) hullámként távozik. A töltés a csavarodások száma, ezért csak egész lehet.

### 11. Távoli jövő

![Távoli jövő](abrak/11-tavoli-jovo.svg)

A kvantumok tovább nőnek, az anyag belül kicsi kvantumokból álló sziget marad. Egy rácson csak a kvantumméretnél hosszabb hullám terjedhet, ezért sorban elnémul a gamma-, röntgen-, látható és rádiósugárzás. A tér saját hősugárzása viszont mindig terjed. A fekete lyukak párolgása is leállhat, mielőtt elfogynának.

### 12. Fény és elektromágnesesség

![Fény és elektromágnesesség](abrak/12-elektromagnesesseg.svg)


A kvantumok kétféleképpen változhatnak: nyíródhatnak és elfordulhatnak. A nyíródás hulláma a gravitációs hullám (spin-2), az elfordulásé a fény (spin-1). A forgási részből pontosan a Maxwell-egyenletek jönnek ki: az elektromos tér a kvantumok forgási sebessége, a mágneses tér a forgás örvényessége.

$$\mathbf E\propto-\dot{\boldsymbol\varphi},\qquad \mathbf B\propto\nabla\times\boldsymbol\varphi$$

- Mivel a kvantumok súrlódás nélkül forognak (A11), a foton tömege nulla, és a forgó semleges égitesteknek nincs mágneses terük.
- Mivel a tehetetlenség a rugalmas energiából jön (A12), a fény és a gravitációs hullám pontosan ugyanolyan gyors.
- Mivel a forgás ħ adagokban változik (A13), a fény energiája is adagos: E = hf. Az adagosság tehát a tér tulajdonsága, nem a fényé, és a Planck-állandó egy térkvantum legkisebb forgásegysége.

Részletek: [`docs/szamitasok.md`, 9. fejezet](docs/szamitasok.md#9-fény-és-elektromágnesesség).

## Sötét anyag: két lehetséges magyarázat

A QSC két magyarázatot enged meg. A mérések dönthetnek közöttük, és az is lehet, hogy mindkettő igaz.

**(A) Töltés nélküli elemi csomók.** A sötét anyag a kvantumtér legegyszerűbb, töltés nélküli csomóiból áll: a hidrogénnél is elemibb építőkövekből, amelyek töltés híján nem vehettek részt a hidrogén és a többi atom kialakulásában. Gravitálnak, mert összenyomják a teret, de nincs bennük csavarodás, ezért a fénnyel (a kvantumok forgási hullámával) nem hatnak kölcsön, és egymáson áthaladhatnak. Elég nehéznek (lassúnak) kell lenniük ahhoz, hogy a galaxisok kialakulhassanak. Ezek nem a közönséges anyag (protonok, elektronok) elmaradt darabjai: azok mennyiségét a könnyű elemek aránya és a háttérsugárzás kb. 5%-ra rögzíti, a sötét anyag pedig kb. 27%.

**(B) Kvantumméret-hatás.** Nincs külön sötét anyag: a galaxisok szélén, ahol az összenyomódás már nagyon gyenge, a kvantumok kozmikus növekedése összemérhetővé válik vele, és ez kívülről többletgravitációnak látszik. A galaxisok forgásában megfigyelt gyorsulási küszöb (a₀ ≈ 1,2·10⁻¹⁰ m/s²) szinte pontosan megegyezik a tágulásból képzett értékkel:

$$\frac{c\,H_0}{2\pi}\approx1{,}1\cdot10^{-10}\ \text{m/s}^2$$

A standard modellben ez véletlen; a QSC-ben természetes lenne, mert ugyanaz a közeg felel a tágulásért és a gravitációért.

| | (A) csomók | (B) kvantumméret-hatás |
| --- | --- | --- |
| Galaxisok forgása | működik | nagyon jól működik |
| Lövedék-halmaz (a tömeg elválik a gáztól) | működik | nehezen magyarázható |
| A háttérsugárzás csúcsai | működik | nehezen magyarázható |
| Kell-e új anyag | igen | nem |

## Mit magyaráz meg?

A mai fizikában az alábbiak közül sok külön alapfeltevés. A QSC-ben mind ugyanannak a közegnek a következménye:

| Jelenség | A QSC magyarázata | Alaptétel |
| --- | --- | --- |
| Newton-féle vonzás és a Naprendszer relativisztikus tesztjei | a gerjesztés-átadás lassul az összenyomott kvantumokban | A4, A5 |
| Minden test egyformán esik | minden anyag ugyanannak a közegnek a csomója | A10 |
| A háttérsugárzás hűlése | a kvantumok hőjüket a növekedésükre fordítják | A6 |
| Hova megy a fény energiája a vöröseltolódásnál | a fény munkát végez a növekvő kvantumokon: az energia nem vész el, a növekedésükbe megy | A6 |
| Gyorsuló tágulás sötét energia nélkül | a falakban lassabb az óra, mint az üregekben | A5, A9 |
| A vákuumenergia nem gravitál | egyenletes, ezért nem sűrít | A4 |
| A gravitációs hullámnak csak két polarizációja van | a közeg dinamikusan összenyomhatatlan | A8 |
| Fény és gravitációs hullám: spin-1 és spin-2 | elfordulás, illetve nyíródás | A7 |
| Maxwell-egyenletek | a kvantumok forgási hulláma | A7, A11 |
| A foton tömege nulla, a forgó bolygóknak nincs saját mágneses terük | a kvantumok súrlódás nélkül forognak | A11 |
| A fény és a gravitációs hullám pontosan egyforma gyors | a tehetetlenség a rugalmas energiából jön | A12 |
| A fény adagokban jön (E = hf) | a kvantumok forgása ħ egységekben változik | A13 |
| A töltés egész szám | a csavarodások száma egész | A10 |
| Fekete lyuk információvesztés nélkül | a horizontot semmi nem lépi át | A1, A5 |

## Jóslatok és mérések

| Mennyiség | QSC jóslata | Standard / mért | Viszony |
| --- | --- | --- | --- |
| Merkúr perihélium-elfordulása | 42,98″/évszázad | 42,98 ± 0,04″ | egyezik |
| Fényelhajlás a Nap szélén | 1,751″ | 1,75″ | egyezik |
| Shapiro-késés (γ) | 1 | 1 ± 2·10⁻⁵ | egyezik |
| Geodetikus precesszió (Gravity Probe B) | 6606 mas/év | 6602 ± 18 | egyezik |
| Frame dragging (Gravity Probe B) | ~39 mas/év | 37,2 ± 7,2 | egyezik, feltétellel |
| Gravitációs hullám sebessége | c (A12) | c (10⁻¹⁵) | egyezik |
| Gravitációs hullám polarizációja | csak + és × | csak + és × | egyezik, feltétellel |
| A fény és a gravitációs hullám sebessége | pontosan azonos (A12) | 10⁻¹⁵-en belül azonos | egyezik |
| Foton tömege | 0 (A11) | < 10⁻¹⁸ eV | egyezik |
| Forgó semleges égitest saját mágneses tere | nincs (A11) | nincs | egyezik |
| Fényadag energiája | E = ħω (A13) | E = hf | egyezik |
| Vákuumenergia gravitációs hatása | nincs (egyenletes, nem sűrít) | ~10¹²³-szor kisebb a jósoltnál | egyezik |
| Mágneses monopólus | léteznie kell | nem találták | tesztelhető |
| Háttérsugárzás hűlése | T ∝ (1+z) | T ∝ (1+z) | egyezik |
| Az univerzum kora (falakban) | 13–15 milliárd év | 13,8 milliárd év | egyezik |
| Az univerzum kora (tér átlaga) | 17–19 milliárd év | egyetlen kor | új jóslat |
| Sötét energia | 0% | 69% | eltér |
| Óraütem-különbség falak és üregek között | ~35% | ~10⁻⁵ | új jóslat |
| Térkvantum mérete ma | 1,6·10⁻³⁵ – 4·10⁻²⁶ m | folytonos tér | új jóslat |
| Fekete lyuk horizontja | nincs átlépés, az információ megmarad | átlépés | elvi eltérés |
| Gravitációshullám-visszhang | 0,04–0,5 s | nincs megerősített | tesztelhető |

A mért értékek egy részét forrásból még ellenőrizni kell; lásd a [`docs/szamitasok.md`](docs/szamitasok.md) végét.

## Nyitott kérdések

- Mi hozza létre az összenyomódás 1/r-es lecsengését? A közönséges rugalmas kiszorítás ezt nem adja meg; egy, a tömeggel arányos állandósult energiacsere igen.
- Levezethető-e a falak és üregek közötti kb. 35%-os óraütem-különbség?
- Miért stabilak a természeti állandók? A kvantumok nőnek, az anyag nem (A9), mégis a finomszerkezeti állandó a kvazárok és az Oklo-reaktor alapján legalább milliomodnyi pontossággal, G pedig évi kb. 10⁻¹²-nél kisebb eltéréssel állandó. Erre magyarázat kell, például hogy az anyag mindig a helyi kvantumokhoz méri magát.
- Milyen csomótípusok stabilak, és megfelelnek-e a mért részecskecsaládoknak?
- Miért éppen ħ a térkvantumok forgásegysége, és miért ugyanaz minden részecskére? Levezethető-e a töltés kvantáltsága a csomók topológiájából?
- Levezethető-e a sötét és a közönséges anyag 5,4-es aránya a csomók keletkezéséből, illetve az a₀ ≈ cH₀/2π gyorsulási küszöb a kvantumok növekedéséből?

## Reprodukálás

```bash
pip install mpmath numpy scipy pandas sympy
python scripts/gravitacio.py          # Merkúr-perihélium és fényelhajlás
python scripts/szupernova.py <út>     # Pantheon+ illesztések (lásd scripts/README.md)
python scripts/elektromagnesesseg.py  # fény mint forgási hullám, Maxwell, E = hf
python scripts/abrak.py               # az ábrák újragenerálása
python scripts/abrak_en.py            # az ábrák angol változata
```

## Közreműködés

A sejtés célja nem a szerző igazolása, hanem az, hogy kiderüljön: igaz-e. Bárki szabadon továbbviheti, kiszámolhatja, és megcáfolhatja. Különösen hasznos lenne:

- a jóslatok összevetése valódi adatokkal (visszhangkeresés, a Hubble-állandó környezetfüggése);
- az 1/r-es összenyomódás és a csomótípusok matematikai kidolgozása;
- a töltés kvantáltságának és a ħ forgásegységnek a levezetése a csomók topológiájából;
- hibák jelzése a számításokban.

Észrevételeket, cáfolatokat és javításokat issue-ként vagy pull requestként lehet beküldeni.

## Hivatkozás és licenc

A szöveg és az ábrák [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) licenc alatt használhatók, a kód MIT licenc alatt. Hivatkozáshoz lásd a [`CITATION.cff`](CITATION.cff) fájlt, vagy használd a [10.5281/zenodo.25231906](https://doi.org/10.5281/zenodo.25231906) DOI-t, amely mindig a legújabb változatra mutat.
