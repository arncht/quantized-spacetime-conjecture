# QSC – részletes számítások

[English version](en/calculations.md)

Ez a fájl a [README](../README.hu.md) és a [részletek](reszletek.md) állításai mögötti számításokat tartalmazza. A Merkúr-pálya, a fényelhajlás, a gyorsulások, a szupernóva-illesztések, a fekete lyukas idők, valamint a 9–11. fejezet számai a [`scripts/`](../scripts/) mappa programjaival reprodukálhatók; a többi érték kézi számítás vagy becslés.

## 1. Gravitáció

### 1.1 A metrika

A kvantumok három **feltételezett** tulajdonsága egy tömeg körül: √u arányban csökkenő sugárirányú méret, változatlan érintőirányú méret, és ugyanúgy √u arányban lassuló gerjesztés-átadás (óra). Ebből:

$$ds^2=-u\,c^2dt^2+\frac{dr^2}{u}+r^2d\Omega^2,\qquad \frac{\ell}{\ell_\infty}=\frac{\nu}{\nu_\infty}=\sqrt u,\qquad u=1-\frac{2GM}{c^2r}$$

Ez a Schwarzschild-metrika. Itt r a területi sugár (az r sugarú gömb felszíne 4πr²), t pedig a távoli megfigyelő órája. A dr²/u tag azt jelenti, hogy dr-re dr/√u helyi hossz jut, ezért ha a kvantum a helyi vonalzó, a sugárirányú mérete √u-val arányos. Korábban itt ℓ/ℓ∞ = u állt; az nem ezt a metrikát adja, és a helyben mért fénysebesség sem maradna c.

Az u(r) alakja, valamint az óra és a méret √u szabálya bemenő feltevés: a közeg mozgásegyenleteiből egyik sincs levezetve. Az alábbi egyezések ezért azt mutatják, hogy a feltevések az általános relativitáselmélettel azonos jóslatot adnak, nem azt, hogy a közeg szükségszerűen így viselkedik.

**Melyik gyorsulás?** A „g” több különböző mennyiséget jelölhet:

| Mennyiség | Mivel mérjük | Értéke |
| --- | --- | --- |
| Koordinátagyorsulás, \|d²r/dt²\|, nyugalomból induló testre | r és a távoli óra (t) | u·GM/r² |
| Sugárirányú esés, \|d²r/dτ²\| | r és az eső test saját órája (τ) | GM/r² (pontosan) |
| Helyi sajátgyorsulás, nyugvó megfigyelőre | helyi gyorsulásmérő | GM/(r²√u) |
| Vöröseltolódással súlyozott gyorsulás: √u-szor a helyi | a távolba átszámított érték | (c²/2)·du/dr = GM/r² (pontosan) |

A helyi érték a helyi vonalzóval vett gradiensből is megkapható: −c²·√u·d(ln √u)/dr. Gyenge térben mind a négy ugyanaz, a Newton-féle GM/r². A Nap felszínén a koordinátagyorsulás 4·10⁻⁶-nal kisebb, a helyi 2·10⁻⁶-nal nagyobb nála; 3r_s-nél viszont már 0,67, illetve 1,22 a szorzó.

### 1.2 Az óra és a méret kapcsolata

A változatok 40 jegyű pályaintegrálással (`scripts/gravitacio.py`). A vonzás oszlopa a vöröseltolódással súlyozott gyorsulás gyenge térben:

| Óra üteme | Sugárirányú méret | Vonzás (g / g_Newton) | Merkúr perihélium (″/évszázad) | Fényelhajlás a Nap szélén (″) |
| --- | --- | --- | --- | --- |
| √u | √u | 1,000 | 42,98 | 1,751 |
| u | változatlan | 2,000 | 42,98 (*) | 1,751 |
| u | √u | 2,000 | 57,31 (*) | 2,627 |
| állandó | √u | 0 | nincs kötött pálya | 0,876 |
| √u, de u = exp(−r_s/r) | √u | 1,000 | 28,65 | 1,751 |
| Mért érték | | 1 | 42,98 ± 0,04 | 1,75 |

(*) A Merkúr mért pályaalakjával és keringésszámával. Ezeket a változatokat a kétszeres vonzás zárja ki: a keringési idő a mértnél √2-ször rövidebb lenne.

A puszta térbeli összenyomás nem okoz esést, és csak fele akkora fényelhajlást ad. Az esést az ütem lassulása okozza. A Merkúr és a fényelhajlás egyezése önmagában nem elég: a második sor mindkettőt visszaadja, mégis hibás.

### 1.3 Honnan jön az 1/r?

| Mechanizmus | Összenyomódás a távolsággal | Eredmény |
| --- | --- | --- |
| Rugalmas kiszorítás | elmozdulás ∝ 1/r², térfogatváltozás a testen kívül 0, nyírás ∝ 1/r³ | kizárva; két ilyen test nem is vonzza egymást (Eshelby) |
| Tömeggel arányos állandósult energiacsere, diffúzióval | ∝ M/r | első rendben működik, másodrendben nem (lásd lent) |
| Mezőegyenlet-posztulátum | ∝ M/r | működik, de nem magyaráz |

Állandósult diffúziónál:

$$\nabla^2\delta T=-\frac{q}{\kappa}\;\Rightarrow\;\delta T(r)=\frac{Q}{4\pi\kappa r},\qquad \sqrt u=\frac{\ell}{\ell_\infty}=\frac{T_\infty}{T}\;\Rightarrow\;1-u\approx\frac{2GM}{c^2r}$$

A forráserőnek (Q) a tömeggel kell arányosnak lennie, nem a fényességgel.

Ez csak első rendben adja a kívánt alakot. A legegyszerűbb, lineáris diffúzióval √u = 1/(1 + GM/(c²r)), vagyis u ≈ 1 − 2GM/(c²r) + 3(GM/(c²r))². A másodrendű tag miatt (ha az óra és a sugárirányú méret továbbra is √u) a Merkúr perihéliuma csak 21,49″/évszázad lenne a mért 42,98″ helyett. A diffúziós kép tehát ebben a formában **nem működik**; nemlineáris egyenletre lenne szükség.

## 2. Fény

Izotróp leírásban a kvantumméret és az ütem is (1 − U)-val csökken, ahol U = GM/(c²r). A távolról mért fénysebesség ezek szorzata:

$$\frac{c_{\text{távolról}}}{c}=\frac{\ell}{\ell_\infty}\cdot\frac{\nu}{\nu_\infty}\approx1-2U$$

Schwarzschild-leírásban a sugárirányú sebesség c·(1 − r_s/r), az érintőirányú c·√(1 − r_s/r):

| Hely | Sugárirányban | Érintőirányban |
| --- | --- | --- |
| Nap felszíne | 0,9999958 c | 0,9999979 c |
| Neutroncsillag felszíne | ~0,66 c | ~0,81 c |
| Fotongömb (1,5 r_s) | 0,33 c | 0,58 c |

**A szemcsés tér terjedési törvénye: nyitott.** A QSC-nek nincs levezetett szabálya arra, hogyan adja tovább egyik kvantum a másiknak a hullámot. Ha a szemcsésség a rövidebb hullámokat négyzetesen lassítja, az általános alak:

$$v_g\approx c\left(1-\eta\,(k\ell)^2\right),\qquad \eta\ \text{ismeretlen}$$

A 9.1 folytonos energiafüggvénye κ = 0 mellett nem ad diszperziót. Ez azonban a szemcsés szerkezetre nem bizonyítja ugyanezt, mert a folytonos leírásban a kvantumok mérete nem szerepel.

Szemléltetésül: a legegyszerűbb kockarácson, ahol minden pont csak a legközelebbi szomszédjához kapcsolódik, a rácstengely mentén η = 1/8, az átló mentén η = 1/24. Korábban az 1/8 szerepelt itt számolási alapként. Ez az érték és a belőle kapott fénykésés **már nem része a QSC állításainak**, mert a közegből nem következik.

**Mit korlátoznak a gammakitörések?** (`scripts/kvantummeret.py`) Az elemzések a négyzetes, nagy energián lassabb fényre a v/c = 1 − (3/2)(E/E_QG,2)² képletet használják, állandó E_QG,2-vel. A QSC-ben a kvantumok a fény útja közben nőnek, ℓ = ℓ₀/(1+z), ezért kℓ állandó. A két alakot összevetve csak az η és a méret **szorzatára** adódik korlát:

$$\eta\,\ell_0^2<\frac32\left(\frac{\hbar c}{E_{\text{QG},2}}\right)^2F(z),\qquad F(z)=\frac{\int_0^z(1+z')^2\,dz'/H(z')}{\int_0^z dz'/H(z')}$$

| Elemzés (95%-os szint) | E_QG,2 (GeV) | η·ℓ₀² felső korlátja | Megengedett η, ha ℓ₀ ≥ 1,1·10⁻²³ m (5.3) |
| --- | --- | --- | --- |
| GRB 090510, Fermi 2013 (a LHAASO-cikk idézi) | 1,3·10¹¹ | 7,1·10⁻⁵⁴ m² | ≲ 6·10⁻⁸ |
| GRB 221009A, [LHAASO 2024](https://arxiv.org/abs/2402.06009) | 6,9·10¹¹ | 1,4·10⁻⁵⁵ m² | ≲ 10⁻⁹ |
| GRB 221009A, [Hua et al. 2026](https://doi.org/10.3390/universe12010003) | 1,37·10¹² | 3,6·10⁻⁵⁶ m² | ≲ 3·10⁻¹⁰ |

Önmagában a kvantumméretre ezek a mérések **nem adnak korlátot**, csak akkor, ha η ismert. Az utolsó két sor ugyanazt a kitörést elemzi: külön elemzések, de nem független megfigyelések. Mindegyik felteszi, hogy a különböző energiájú fény kibocsátása közti késést jól kezeli; Hua és munkatársai jelzik, hogy a forrás saját késése enyhítheti a korlátot.

Nem szerepel a táblázatban [Xi és Shu 2025-ös elemzése](https://arxiv.org/abs/2508.00656), amely szintén a GRB 221009A-t vizsgálja. Az átszámítása nem következetes: a (3) és (5) egyenletéből a legszigorúbb esetre kb. 1,1·10¹² GeV jön ki, nem a közölt 10¹³ GeV.

## 3. Gravitációs hullámok és forgás

Rugalmas közegben az összenyomási és a nyírási hullám sebességének aránya:

$$\frac{c_L}{c_T}=\sqrt{\frac{2(1-\nu)}{1-2\nu}}$$

| Poisson-szám | c_L / c_T |
| --- | --- |
| 0 | 1,41 |
| 0,25 | 1,73 |
| 0,40 | 2,45 |
| 0,49 | 7,1 |
| 0,499 | 22,4 |

Mivel a nyírási hullám sebessége c (GW170817), az összenyomási hullám fénynél gyorsabb lenne. Ilyen polarizációt nem mérünk, ezért **feltesszük**, hogy a Vákuum II dinamikusan összenyomhatatlan (ν → 1/2).

Ez a határeset önmagában nem oldja meg a problémát. Ha ν → 1/2, akkor c_L → ∞: az összenyomási hullám kényszerfeltétellé (∇·**u** = 0) válik, a nyomás pedig azonnal terjed. Ezt össze kell egyeztetni a relativitással, és azzal is, hogy a QSC-ben maga a gravitáció összenyomódás. Ehhez a közeg teljes dinamikája kell, ami még hiányzik.

A forgó test okozta elcsavarodás 1/r³ szerint gyengül; ez a Lense–Thirring-precesszió távolságfüggése. Gravity Probe B (poláris pálya, átlagolt):

| Hatás | GR-jóslat | Mért |
| --- | --- | --- |
| Frame dragging | 39,2 mas/év | 37,2 ± 7,2 |
| Geodetikus precesszió | 6606 mas/év | 6602 ± 18 |

## 4. Termodinamika

Sugárzásszerű kvantumra (U = aT⁴V, P = U/3V):

$$dU=-P\,dV\;\Rightarrow\;T\,V^{1/3}=\text{állandó}\;\Rightarrow\;T\propto\frac{1}{\ell}$$

Ha a kvantumok hője gravitál, a korai univerzumban extra sugárzásként jelenne meg. N_eff = 2,99 ± 0,17 alapján (ΔN_eff < 0,3) a kvantumok hőenergiája legfeljebb a fotonokénak kb. 7%-a lehet.

**Hova megy a fény energiája a vöröseltolódásnál?** Egy foton energiája E = hc/λ, és λ a kvantumokkal együtt nyúlik (λ ∝ ℓ), ezért E ∝ 1/ℓ. A standard kozmológiában az elveszett energia kérdése kényes, mert a táguló téridőben nincs globális energiamegmaradás. A QSC a következő választ javasolja: a fénygáz nyomást gyakorol a kvantumokra (P = U/3V), és munkát végez rajtuk, miközben nőnek:

$$dU_{\text{fény}}=-P\,dV\;\Rightarrow\;U_{\text{fény}}\propto V^{-1/3}\propto\frac{1}{\ell}$$

Ez pontosan a mért vöröseltolódás és a háttérsugárzás T ∝ 1/ℓ hűlése. Ugyanez a törvény adja az ℓ ∝ 1/T szabályt (A6) is.

**Az elszámolás másik fele hiányzik.** A fenti egyenlet csak azt mutatja meg, mennyi energiát ad le a fény. Ahhoz, hogy az energia ne vesszen el, a közegnek ugyanennyit kell felvennie:

$$dU_{\text{közeg}}=+P_{\text{fény}}\,dV$$

Nincs megadva, melyik energiatag nő ennyivel. A kvantumok saját hője nem lehet az, mert A6 szerint az is csökken a növekedés közben, vagyis annak is kell egy fogadó. Szóba jöhet a közeg rugalmas vagy mozgási energiája, de ehhez a tágulás mozgásegyenlete kell. Addig a „nem vész el” feltevés, nem eredmény.

## 5. Kozmológia

### 5.1 Szupernóva-illesztések

Pantheon+ (1580 szupernóva, z > 0,01, teljes STAT+SYS kovariancia, az abszolút fényesség analitikusan kiintegrálva):

| Modell | Paraméter | Δχ² a ΛCDM-hez |
| --- | --- | --- |
| ΛCDM | Ωm = 0,333 | 0 |
| Falak és üregek (Timescape) | üregarány 0,85 | 5,1 |
| Hatványtörvény, ℓ ∝ t^p | p = 1,402 | 8,5 |
| Kvantumhatárok energiája + anyag (D = 2) | Ωm = 0,15 | 2,4 |
| Ugyanez, Ωm = 0,31 rögzítve | — | 43,5 |
| Egyenletes növekedés, ℓ ∝ t | — | 104 |
| Csak anyag | — | 693 |

A hatványtörvényű változat a korai univerzummal ütközik (a könnyű elemek 16 ezer év alatt keletkeznének, nem 3 perc alatt). A falak–üregek változatban az üregek hatása a korai univerzumban várhatóan elhanyagolható, de ezt külön számítás még nem ellenőrizte.

A távolságok külső (1 + z) szorzója minden modellnél a Naprendszerből mért vöröseltolódás (z_HEL), a kozmológiai távolságé a háttérsugárzáshoz viszonyított (z_HD). A Timescape-sornál korábban mindkettő z_HD volt, ebből jött a régi 6,3-es érték.

A falak–üregek sor a Timescape-modell (Wiltshire) illesztése, nem a QSC-ből levezetett tágulási törvényé. A QSC-t csak akkor támasztja alá, ha a Timescape-dinamika a kvantumok viselkedéséből levezethető; ez nyitott.

### 5.2 Az univerzum kora (falak–üregek kép)

| Paraméterek | Falakban mért kor | A tér átlagában |
| --- | --- | --- |
| Üregarány 0,70, H₀ = 61,7 | 14,2 milliárd év | 17,6 milliárd év |
| Üregarány 0,85, H₀ = 67,7 | 14,1 milliárd év | 18,6 milliárd év |
| Üregarány 0,85, H₀ = 73 | 13,0 milliárd év | 17,3 milliárd év |

A Timescape-képleteket (Wiltshire, 2009) emlékezetből írtam fel; a z = 0 határesetet ellenőriztem.

### 5.3 Kvantumméret a múltban: az alsó korlát

Ha ℓ ∝ 1/T, és a kvantum nem lehet kisebb ℓ_min-nél, akkor ahhoz, hogy T hőmérsékleten már létezzen,

$$\ell_0\ge\ell_{\min}\,\frac{T}{T_0},\qquad T_0=2{,}7\ \text{K}$$

ℓ_min = Planck-hossz mellett, a 2. fejezet LHAASO-korlátjával összevetve:

| Mikor kellett már léteznie? | Hőmérséklet | ℓ₀ legalább | Megengedett η |
| --- | --- | --- | --- |
| Háttérsugárzás felszabadulása | ~3000 K | 2·10⁻³² m | gyakorlatilag bármekkora |
| Könnyű elemek keletkezése | ~10⁹ K | 6·10⁻²⁷ m | ≲ 4·10⁻³ |
| Protonok kialakulása | ~1,8·10¹² K (~20 µs) | **1,1·10⁻²³ m** | ≲ 10⁻⁹ |

**Az utolsó sor a mérvadó**, mert az A10 szerint az anyag a kvantumközeg csomója: proton nem létezhetett kvantumok előtt. A korlát három feltevésen áll: ℓ ∝ 1/T a korai univerzumban is (A6), a legkisebb méret a Planck-hossz, és az anyag kvantumokból áll (A10).

**Döntés a mérethatárok ütközéséről.** Az η = 1/8 rácsmodell legfeljebb 1,1·10⁻²⁷ m-es kvantumot engedne meg, tízezerszer kisebbet a fenti alsó korlátnál. A rácsmodell szemléltető példa volt, nem a QSC közegéből származott, ezért ez esett ki. Az A6, az A10 és a Planck-hossznyi legkisebb méret marad.

Ennek ára van: a szemcsés térnek szinte tökéletesen diszperziómentesnek kell lennie (η ≲ 10⁻⁹, ha a késés négyzetes). Hogy **miért** lenne ilyen, arra a QSC-nek még nincs magyarázata. Lehet, hogy egy szimmetria kioltja a négyzetes tagot, de ezt a kvantumok közti kölcsönhatásból kell levezetni. Ha ez nem sikerül, a fenti három feltevés valamelyikét kell módosítani.

**Durva felső becslés.** Ha a kvantumnál jóval rövidebb hullám nem terjedhet (7. fejezet), akkor a legrövidebb hullámú észlelt fény is korlátoz. A LHAASO [1,4 PeV-es fotonjának](https://www.nature.com/articles/s41586-021-03498-z) hullámhossza 8,9·10⁻²² m, ezért

$$10^{-23}\ \text{m}\lesssim\ell_0\lesssim10^{-21}\ \text{m}$$

A felső határ csak nagyságrendi, mert a pontos szorzó az ismeretlen terjedési törvénytől függ. Ez nem mért méret, hanem az a tartomány, amelyben a jelenlegi feltevések együtt megállhatnak.

### 5.4 Méret és kvantumszám

| Mai kvantumméret | Kvantum a látható univerzum sugara mentén | Összesen |
| --- | --- | --- |
| 1,1·10⁻²³ m (alsó korlát, 5.3) | legfeljebb ~4·10⁴⁹ | legfeljebb ~3·10¹⁴⁹ |
| 1,6·10⁻³⁵ m (Planck-hossz, csak összehasonlításul) | ~3·10⁶¹ | ~9·10¹⁸⁴ |

## 6. Fekete lyukak

Minden érték nem forgó testre vonatkozik (`scripts/fekete_lyuk.py`). Három dolgot kell szétválasztani.

**(a) Teknőckoordináta.** Sugárirányú fényre c dt = dr/u, ennek integrálja

$$r_*(r)=r+r_s\ln\left(\frac{r}{r_s}-1\right),\qquad r_*\;\xrightarrow{\;r\to r_s\;}\;-\infty$$

Ez hosszúság dimenziójú koordináta, nem idő.

**(b) Kijutási idő.** Az r-ből induló fény a távoli óra szerint ennyi idő alatt ér R-be:

$$\Delta t=\frac{r_*(R)-r_*(r)}{c}=\frac1c\left[R-r+r_s\ln\frac{R-r_s}{r-r_s}\right]\;\xrightarrow{\;r\to r_s\;}\;+\infty$$

A távoli óra végtelen ideje nem bizonyítja, hogy a horizontot semmi nem lépi át. A végtelenből ejtett test saját órája szerint az r-ből r_s-ig tartó esés véges:

$$\tau=\frac{2r_s}{3c}\left[\left(\frac{r}{r_s}\right)^{3/2}-1\right]$$

Például 10 naptömegnél 3r_s-től 0,28 ms.

**(c) Horizont nélküli felszín.** Ez a QSC külön feltevése: a kvantumok legkisebb mérete miatt a Schwarzschild-metrika egy r₀ > r_s felszínnél véget ér, ahol u = u_min > 0, és a felszín visszaveri a hullám egy részét. Az ilyen objektum keletkezése, stabilitása és visszaverő képessége nincs kidolgozva. A visszhangok becslése ezen a feltevésen áll.

Halványodás összeomló testnél (ez még a horizontos Schwarzschild-eset eredménye):

| Objektum | Vöröseltolódás e-szereződése (2r_s/c) | Fényesség e-szeres csökkenése (3√3·GM/c³) |
| --- | --- | --- |
| 10 naptömeg | 0,20 ms | 0,26 ms |
| 62 naptömeg | 1,2 ms | 1,6 ms |
| Sgr A* | 85 s | 110 s |
| M87* | 1,5 nap | 1,9 nap |

**Visszhangok.** A késés a fénygömb (1,5 r_s) és a felszín közötti oda-vissza út ideje:

$$\Delta t=\frac{2}{c}\left[r_*(1{,}5\,r_s)-r_*(r_0)\right]\approx2\,\frac{r_s}{c}\left(|\ln u_{\min}|-0{,}19\right)$$

Az állandó: 1,5 + ln 0,5 − 1 = −0,193. Mivel a méretarány √u:

$$u_{\min}=\left(\frac{\ell_{\min}}{\ell_\infty}\right)^2$$

Ha ℓ_min a Planck-hossz, és ℓ∞ a mai alsó korlát, 1,1·10⁻²³ m (5.3), akkor u_min = 2,3·10⁻²⁴. Nagyobb ℓ∞-nel u_min kisebb, a késés pedig hosszabb, ezért a „QSC” oszlop **alsó korlát**. A függés gyenge (logaritmikus): az 5.3 durva felső határa közelében is csak kb. 12–17%-kal hosszabb a késés.

| Objektum | u_min = 10⁻¹⁰ | QSC: u_min = 2,3·10⁻²⁴ | u_min = 10⁻⁴⁰ | u_min = (ℓ_P/r_s)² |
| --- | --- | --- | --- | --- |
| 10 naptömeg | 0,0045 s | 0,011 s | 0,018 s | 0,036 s |
| 62 naptömeg | 0,028 s | 0,066 s | 0,11 s | 0,23 s |
| 142 naptömeg | 0,064 s | 0,15 s | 0,26 s | 0,52 s |
| Sgr A* | 32 perc | 77 perc | 2,2 óra | 4,9 óra |
| M87* | 34 nap | 80 nap | 136 nap | 328 nap |

Az utolsó oszlop az irodalomban szokásos feltevés: a felszín nagyjából Planck-hossznyi (itt 2ℓ_P) sajáttávolságra van a horizonttól. A korábban közölt 0,04–0,5 s ebből jött, nem a kvantumok legkisebb méretéből. A QSC saját feltevéseiből 10–142 naptömegre legalább kb. 0,011–0,15 s adódik. Forgó testre a számok módosulnak.

## 7. Távoli jövő

**A terjedés határa (feltételes).** A fejezet azt teszi fel, hogy a kvantumnál jóval rövidebb hullám nem terjedhet. A pontos határ a nyitott terjedési törvénytől függ (2. fejezet). Szemléltetésül a legegyszerűbb rács szerepel, ahol ω = (2c/ℓ)·sin(kℓ/2), tehát a legnagyobb frekvencia k = π/ℓ-nél:

$$f_{\max}=\frac{c}{\pi\ell}$$

Az ilyen frekvenciájú fény üres térbeli hullámhossza λ₀ = c/f = πℓ, a rácson mérve viszont λ = 2ℓ. Egy anyagi forrás **adott frekvenciájú** fényt bocsát ki, ezért a táblázat feltétele λ₀ > πℓ. Más terjedési törvénynél a π szorzó más lenne, ami az időpontokat eltolja, a sorrendet nem.

A határ az **újonnan kibocsátott** fényre vonatkozik. A már úton lévő fény a kvantumokkal együtt nyúlik, ezért a hullámhossza mindig ugyanannyi kvantum marad, és nem éri el a határt.

A QSC-nek nincs saját tágulási törvénye, ezért a két oszlop két ismert szélső eset, nem QSC-jóslat. Az exponenciális tágulás a standard, sötét energiás modell jövője. A legkésőbbi időpontok (mai ℓ = 1,1·10⁻²³ m, `scripts/kvantummeret.py`; gamma 10⁻¹² m, röntgen 10⁻¹⁰ m, látható 5·10⁻⁷ m):

| Esemény | Exponenciális tágulás | Csak anyaggal lassuló tágulás |
| --- | --- | --- |
| A kvantumok elérik a proton méretét | ~330 milliárd év | ~10²² év |
| Gamma-sugárzás elnémul | ~430 milliárd év | ~7·10²⁵ év |
| Röntgen elnémul | ~510 milliárd év | ~7·10²⁸ év |
| Látható fény elnémul | ~660 milliárd év | ~3·10³⁴ év |
| Rádió (1 m) elnémul | ~910 milliárd év | ~7·10⁴³ év |

Nagyobb mai kvantummérettel minden korábban jön: az 5.3 durva felső határa közelében (3·10⁻²² m) a proton méretét kb. 270, a látható fény határát kb. 600 milliárd év alatt érnék el exponenciális táguláskor.

**Fekete lyukak párolgása (feltételes becslés).** Az alábbiak a Hawking-sugárzás szokásos hőmérsékletét és ütemét használják, amelyet horizonttal rendelkező fekete lyukra vezettek le. A QSC horizont nélküli objektumára (6. fejezet) nincs kidolgozva, hogy sugároz-e, milyen hőmérsékleten és milyen gyorsan. A táblázat ezért csak azt mutatja meg, mi történne, **ha** az objektum ugyanúgy sugározna, mint egy szokásos fekete lyuk.

A párolgás feltétele ekkor:

$$T_{\text{kvantum}}<T_{\text{fekete lyuk}}<\sim3\cdot10^{19}\times T_{\text{kvantum}}$$

| Forgatókönyv (naptömegű fekete lyuk) | Párologni kezd | Leáll | Elpárolog? |
| --- | --- | --- | --- |
| Exponenciális, ℓ = 1,1·10⁻²³ m | ~320 milliárd év | legkésőbb ~780 milliárd évvel később | nem |
| Csak anyag, ℓ = 1,1·10⁻²³ m | ~4·10²¹ év | legkésőbb ~7·10⁵⁰ év | nem |
| Csak anyag, Planck-méretű kvantum | ~4·10²¹ év | ~4·10⁶⁸ év | igen |

A teljes párolgáshoz kb. 2·10⁶⁷ év kellene, ezért csak az utolsó esetben fejeződik be. A ma Planck-méretű kvantum viszont nem fér össze az 5.3 alsó korlátjával, vagyis a QSC jelenlegi feltevéseivel a párolgás leállna a vége előtt.

## 8. Sötét anyag

**(A) Töltés nélküli csomók.** A közönséges (barionos) anyag mennyiségét a könnyű elemek aránya és a háttérsugárzás egymástól függetlenül kb. 5%-ra rögzíti, a sötét anyag kb. 27% (arány ≈ 5,4). A sötét anyag ezért nem lehet szabad proton, elektron vagy kvark. A kvarkok az első kb. 10 μs után protonokká és neutronokká álltak össze. Töltés nélküli, elég nehéz csomók a háttérsugárzás előtt is léteztek, nincs bennük csavarodás, ezért nem hatnak kölcsön a fénnyel, és stabilak.

**(B) Kvantumméret-hatás.** A galaxisok forgási görbéiben megfigyelt gyorsulási küszöb:

$$a_0\approx1{,}2\cdot10^{-10}\ \text{m/s}^2,\qquad \frac{cH_0}{2\pi}=\frac{3\cdot10^{8}\cdot2{,}27\cdot10^{-18}}{2\pi}\approx1{,}1\cdot10^{-10}\ \text{m/s}^2\quad(H_0=70\ \text{km/s/Mpc})$$

**Miért nem lehet a sötét anyag a kvantumok saját tömege?** Ha minden kvantumnak állandó nyugalmi energiája lenne, kozmikus szinten úgy hígulna, mint az anyag (∝ 1/V). A mért sötétanyag-sűrűséghez (kb. 2,2·10⁻²⁷ kg/m³) egy 1,1·10⁻²³ m-es kvantumnak kb. 3·10⁻⁹⁶ kg kellene. A galaxisok körül viszont a sötét anyag kb. százezerszer sűrűbb az átlagnál, a kvantumok sűrűsége pedig az összenyomódás miatt csak kb. 10⁻⁶ arányban nő. Halót ez nem tud kialakítani.

**Kizárt jelölt: csillag eredetű fekete lyukak.** A mikrolencsézési mérések a legtöbb tömegtartományban kizárják; tudtommal csak a kisbolygó-tömegű (kb. 10¹⁴–10¹⁹ kg-os) ősi fekete lyukak ablaka nyitott.

## 9. Fény és elektromágnesesség

A sejtés szerint a fény és a gravitációs hullám ugyanannak a közegnek két rezgési módja: a gravitációs hullám a kvantumok **nyíródásának**, a fény a kvantumok **saját elfordulásának** hulláma. A fényre ez vákuumban működik, a gravitációs hullámra a jelenlegi alakjában nem (9.2). A számítások a [`scripts/elektromagnesesseg.py`](../scripts/elektromagnesesseg.py) programmal ellenőrizhetők.

### 9.1 A közeg

A közeget két háromkomponensű mező írja le: az elmozdulás (**u**) és a saját elfordulás (**φ**), ez pontonként összesen hat szabadsági fok. Ez a mikropoláris (Cosserat-féle) rugalmas közeg. Izotróp esetben az energiasűrűség:

$$W=\mu\,\varepsilon_{ij}\varepsilon_{ij}+\frac{\lambda}{2}(\operatorname{tr}\varepsilon)^2+\kappa\left|\tfrac12\nabla\times\mathbf u-\boldsymbol\varphi\right|^2+\frac{\gamma}{2}\left|\nabla\times\boldsymbol\varphi\right|^2$$

A mozgási energia ½ρ·u̇² + ½ρj·φ̇², ahol j a kvantum forgási tehetetlensége (nagyjából ℓ²/10). A κ tag azt méri, mennyire fordul el a kvantum a környezete együttes forgásához képest.

### 9.2 Két keresztirányú hullám

A 9.1 energiafüggvényéből (L = mozgási energia − W) a mozgásegyenletek:

$$\rho\ddot{\mathbf u}=\mu\nabla^2\mathbf u+(\lambda+\mu)\nabla(\nabla\cdot\mathbf u)-\kappa\,\nabla\times\left(\tfrac12\nabla\times\mathbf u-\boldsymbol\varphi\right)$$

$$\rho j\ddot{\boldsymbol\varphi}=2\kappa\left(\tfrac12\nabla\times\mathbf u-\boldsymbol\varphi\right)-\gamma\,\nabla\times(\nabla\times\boldsymbol\varphi)$$

A keresztirányú hullámok diszperziós egyenlete ebből:

$$\left[\left(\mu+\tfrac{\kappa}{2}\right)k^2-\rho\omega^2\right]\left[\gamma k^2+2\kappa-\rho j\omega^2\right]-\kappa^2k^2=0$$

| Ág | k → 0 | κ = 0 esetén | Polarizáció | Megfelel |
| --- | --- | --- | --- | --- |
| Nyírási | ω² ≈ μk²/ρ | ω = k√(μ/ρ) | két vektor-mód, 90°-ra (spin-1) | a sejtés szerint a gravitációs hullám, de a spin nem egyezik |
| Forgási | ω² → 2κ/(ρj) | ω = k√(γ/(ρj)) | két vektor-mód, 90°-ra (spin-1) | fény |

Korábban itt μ + κ állt μ + κ/2 helyett; a fenti energiafüggvényből az utóbbi következik. Ezért hosszú hullámoknál a nyírási sebesség κ-tól függetlenül √(μ/ρ): a kvantumok elfordulása ekkor követi a környezetét, és a κ tag nem ad merevséget. A κ = 0 esetre épülő eredményeket (9.3–9.6) a javítás nem érinti.

A hat szabadsági fokból a két ág 2 + 2 módust ad. A maradék kettő longitudinális:

| Módus | Diszperzió | κ = 0 esetén |
| --- | --- | --- |
| Longitudinális **u** | ω² = (λ + 2μ)k²/ρ | változatlan; ennek hiányát külön kell megindokolni (3. fejezet) |
| Longitudinális **φ** | ω² = 2κ/(ρj), nem terjed | ω = 0: nincs visszatérítő erő, ez a 9.4 Gauss-kényszeréhez kapcsolódik |

**A nyírási ág nem spin-2.** A z irányban haladó nyírási hullám elmozdulása **u** = (f(z−ct), g(z−ct), 0). Ennek torzulása

$$\varepsilon_{xz}=\tfrac12f',\quad\varepsilon_{yz}=\tfrac12g',\qquad\varepsilon_{xx}=\varepsilon_{yy}=\varepsilon_{xy}=0$$

A gravitációs hullám + és × polarizációjához a haladásra merőleges síkban kellene torzulás (ε_xx = −ε_yy, illetve ε_xy), de ezek itt nullák. A két nyírási mód a haladási irány körüli θ elforgatásra θ-val fordul el, nem 2θ-val, vagyis spin-1 jellegű. A GW170814 polarizációs mérése a tenzoros módusokat részesíti előnyben a tisztán vektorosakkal szemben, így a modell ebben a formában **ütközik a mérésekkel**.

Lehetséges kiút: a kvantumok saját alakja (A2) önálló, szimmetrikus, nyom nélküli tenzormezőként. Ennek mozgásegyenletét, csatolását az anyaghoz és azt, hogy csak a két tenzoros módus terjed, még ki kell dolgozni.

### 9.3 A11: a kvantumok szabadon elfordulhatnak

Ha κ ≠ 0, a forgási ágnak k = 0-nál frekvenciarése van, vagyis a fotonnak tömege lenne: m_γc² = ħ√(2κ/(ρj)). A mért korlát m_γ < 10⁻¹⁸ eV, ebből:

$$\frac{\kappa}{\rho j}<1{,}2\cdot10^{-6}\ \text{s}^{-2}$$

A kvantum saját forgási skálájához (c²/ℓ²) képest ez legfeljebb 1,5·10⁻⁶⁹ (ℓ = 1,1·10⁻²³ m), illetve 3·10⁻⁹³ (Planck-hossz). A mérés tehát csak felső korlátot ad. A QSC ennél erősebbet tesz fel (A11): a csatolás pontosan nulla, amit szimmetriának kell biztosítania: a kvantum energiája nem függhet az elfordulásától, csak attól, ahogy a szomszédaihoz képest örvényszerűen csavarodik. A κ itt rugalmas merevség, nem súrlódás: energiát tárol, nem emészt fel. A κ = 0 ezért azt jelenti, hogy az elfordulásnak nincs visszatérítő ereje.

**Ez még nem az elektromágnesesség teljes mértékszimmetriája.** κ = 0 mellett a φ → φ + ∇χ eltolás csak időben állandó χ-re hagyja változatlanul a Lagrange-függvényt; időfüggő χ-nél a mozgási tag φ̇ → φ̇ + ∇χ̇ szerint megváltozik. A teljes szimmetriához egy Φ skalárpotenciál is kell:

$$\mathbf E\propto-\dot{\boldsymbol\varphi}-\nabla\Phi,\qquad \boldsymbol\varphi\to\boldsymbol\varphi+\nabla\chi,\quad\Phi\to\Phi-\dot\chi$$

Ekkor a Φ szerinti variáció adja a ∇·**E** = 0 Gauss-kényszert is, amely a 9.4-ben most külön kezdeti feltétel. Hogy Φ mi a kvantumok képében, az nyitott.

Ugyanez a feltétel azt is kizárja, hogy egy test puszta mechanikai forgása a κ csatoláson át mágneses teret keltsen. A forgó test a kvantumok együttes elfordulását (½∇×**u**, frame dragging) kelti, és κ = 0 mellett ez nem forgatja meg a kvantumok saját elfordulását (**φ**). Ez csak erre az egy mechanizmusra vonatkozik: egy összességében semleges testben is folyhatnak elektromos áramok, és ezek mágneses teret keltenek, ahogy a Föld vagy a Nap belsejében.

### 9.4 A Maxwell-egyenletek

κ = 0 mellett a forgási rész Lagrange-függvénye:

$$L=\tfrac12\rho j\,\dot{\boldsymbol\varphi}^2-\tfrac12\gamma\,(\nabla\times\boldsymbol\varphi)^2$$

Ez a forrásmentes elektromágneses tér ½(ε₀E² − B²/μ₀) Lagrange-függvénye (φ⁰ = 0 mértékben), ha

$$\mathbf E\propto-\dot{\boldsymbol\varphi},\qquad \mathbf B\propto\nabla\times\boldsymbol\varphi$$

Ebből ∇·**B** = 0 és ∇×**E** = −∂**B**/∂t azonosan teljesül, a mozgásegyenlet pedig ∇×**B** = (1/c²)∂**E**/∂t. A negyedik egyenlet, a Gauss-törvény nem következik teljesen: a mozgásegyenletből csak az adódik, hogy ∇·**E** időben állandó. Vákuumban a ∇·**E** = 0 ezért kezdeti feltétel. A QSC szerint a források a csomók (A10), de a csomók és a φ mező csatolása, valamint a töltött anyag mozgása nincs kidolgozva. A vákuumbeli rész MacCullagh 1839-es „forgásra rugalmas éter” eredménye, a térkvantumokra alkalmazva.

Szemléletesen: egy töltés körül a kvantumok egyenletesen forognak (elektromos tér), a mágneses tér pedig ott van, ahol ez a forgás örvényt alkot.

### 9.5 A12: egyforma sebesség

$$c_{\text{GW}}^2=\frac{\mu}{\rho},\qquad c_{\text{fény}}^2=\frac{\gamma}{\rho j}$$

A GW170817 szerint a kettő 10⁻¹⁵-en belül egyenlő. A 9.1 energiafüggvényében μ, ρ, γ és j független állandók, tehát az egyenlőség nem következik belőle. Akkor teljesül, ha feltesszük (A12), hogy **a közeg tehetetlensége a saját rugalmas energiájából jön**: ρ = μ/c² és ρj = γ/c². Ennek a két összefüggésnek a levezetése hiányzik. Ha igazak, akkor:

- mindkét sebesség pontosan c,
- ℓ kiesik, így a kvantumok növekedése nem változtatja meg a fénysebességet.

**Az azonos sebességből nem következik azonos elhajlás vagy Shapiro-késés.** Ahhoz az kell, hogy mindkét hullám ugyanabban a metrikában (1.1) terjedjen, vagyis mindkét hullám ugyanúgy csatolódjon a kvantumok összenyomódásához. A 9.1 energiafüggvénye másodfokú, ezért κ = 0 mellett benne a hullámok egyáltalán nem hatnak kölcsön az összenyomódással: a fényelhajlás sem jön ki belőle. A közös metrika most külön feltevés. A levezetéséhez a magasabb rendű tagok kellenek, amelyek megadják, hogyan függ μ, ρ, γ és j az összenyomódástól.

### 9.6 A13 és az E = hf: feltételes kapcsolat

A diszkrét tér önmagában nem ad adagos energiát: egy klasszikus rácson a rezgések amplitúdója folytonos. Az A13 azt teszi fel, hogy a térkvantum perdülete csak ħ egységekben változhat. Ez a fejezet azt rögzíti, meddig jut el ebből a QSC, és hol hiányzik egy lépés.

**(a) Levezetett eredmény.** Körkörösen poláros klasszikus hullámra, **φ** = a(cos(kz−ωt), sin(kz−ωt), 0), a 9.4 Lagrange-függvényéből az energiasűrűség ρjω²a², a spinsűrűség |**φ** × ρj**φ̇**| = ρjωa², tehát

$$\frac{\text{energia}}{\text{perdület}}=\omega$$

**(b) Feltételes következmény.** Ha **ennek a hullámnak** a teljes perdülete ħ-sal változik, akkor az energiája

$$\Delta E=\hbar\omega=hf$$

értékkel változik. Ez egyezik a Planck–Einstein-összefüggéssel.

**(c) Hiányzó lépés.** Az A13-ból a (b) feltétele nem következik, ezért **az általános E = hf nincs levezetve**:

- Az A13 egyetlen térkvantum saját perdületéről szól. A hullámban a saját forgás perdület**sűrűsége** ρj**φ̇**, egy V_q térfogatú kvantum perdülete pedig ennek az integrálja, ∫ρj**φ̇** dV ≈ ρj**φ̇**·V_q, ha a hullámhossz sokkal nagyobb a kvantumnál. Ez ide-oda változik, és egy periódusra vett átlaga nulla. A (b) az egész, sok kvantumra kiterjedő hullám spinjéről szól. A kettő közötti kapcsolat nincs kidolgozva.
- Lineárisan poláros hullámnál a (b) sem segít: van energiája, de a teljes perdülete nulla, tehát a nettó perdület kvantálása semmit nem mond az energiájáról.
- Az egyfotonos statisztika sem következik. Az egyfoton-kísérletekben (Grangier–Roger–Aspect, 1986) egy adagot mindig csak egyetlen detektor nyel el; erre a QSC-nek még nincs magyarázata.

**Összevetésül: a kvantumelmélet szabálya.** Ott minden rezgési módusban a két körforgás külön-külön kvantált; N₊ és N₋ adagnál

$$E=(N_++N_-)\,\hbar\omega,\qquad S=(N_+-N_-)\,\hbar$$

(a nullponti energia nélkül). Ez általánosan megadja az E = hf-et, de **átvett szabály, nem a QSC magyarázata**. A kutatási kérdés az, hogy a térkvantumok A13 szerinti viselkedéséből levezethető-e.

### 9.7 Következmények

1. **Mágneses monopólusok.** Az elfordulás szög, 360° után visszatér önmagába. Ha létezik magányos mágneses pólus, a töltésnek kvantáltnak kell lennie (Dirac-feltétel: e·g = n·h). Hogy a QSC közege megenged-e ilyet, az **nyitott**, és pusztán a periodicitásból nem következik:
   - A 9.4-ben **B** ∝ ∇×**φ**, és ennek divergenciája sima, mindenhol értelmezett **φ** mellett azonosan nulla. Monopólushoz szingularitás, rács vagy foltonként megadott mező kell.
   - Egy merev cella elfordulásainak tere az SO(3). Erre π₂(SO(3)) = 0, vagyis magából a cellák irányítottságából nem adódik topologikusan védett, pontszerű monopólus.
   - Polyakov eredménye olyan rácselméletre vonatkozik, ahol a rácsélekhez rendelt szög a periodikus változó (kompakt U(1)). Meg kellene mutatni, hogy a kvantumok forgása ilyen elméletet ad, és hogy ebben van véges energiájú megoldás.
2. **Közös szemcsésségi korrekció (feltételes).** A QSC nem jósol mérhető késést, mert a mikroszkopikus terjedési törvény nyitott (2. fejezet). Ha mégis van ilyen, a közös közeg miatt a fénynél és a gravitációs hullámnál is v ≈ c(1 − η(kℓ)²) alakú korrekció képzelhető el ugyanazzal az ℓ-lel. Az η a két hullámra eltérhet, mert más kölcsönhatás viszi őket, így a kettő aránya sem ismert. A lineáris tag akkor hiányzik, ha a kvantumok dinamikája tükör- és időtükrözés-szimmetrikus; a csavart csomók miatt ezt külön ellenőrizni kell.

## 10. Vákuumenergia

A kvantumtérelmélet szerint a vákuum energiasűrűsége Planck-hosszú levágással ~ħc/ℓ_P⁴ ≈ 5·10¹¹³ J/m³. A mért sötétenergia-sűrűség ~5·10⁻¹⁰ J/m³, az eltérés ~10¹²³-szoros. Ez a fizika legnagyobb ismert ellentmondása.

A QSC-ben a gravitáció a kvantumok összenyomódásának *különbségét* követi (A4). Az egyenletes vákuumenergia mindenhol egyforma, ezért ebben a képben nem kelt helyi vonzást: nincs olyan irány, amerre a testek esnének.

**A vákuumenergia-problémát ez még nem oldja meg.** Az általános relativitáselméletben az egyenletes energia éppen nem helyi vonzással, hanem a tágulás ütemén keresztül hat, és a 10¹²³-szoros eltérés is ott jelentkezik. Azt kellene megmutatni, hogy a QSC-ben az egyenletes energia a kvantumok növekedését sem befolyásolja. Ehhez saját tágulási egyenlet kell, ami nincs. Addig a „nem gravitál” **feltevés**. Rokon gondolat a mainstreamben is van: az unimoduláris gravitációban a vákuumenergia kiesik az egyenletekből, de a kozmológiai állandó értékét az sem magyarázza meg.

Ha a feltevés igaz, a gyorsuló tágulásnak más oka kell legyen; a QSC erre a falak és üregek eltérő óraütemét javasolja (5. fejezet).

## 11. Mikor számít egy részecske saját gravitációja?

Egy m tömegű részecske a redukált Compton-hullámhosszának (ħ/mc) megfelelő távolságban ennyire sűríti a kvantumokat:

$$\delta u=\frac{2Gm}{c^2}\cdot\frac{mc}{\hbar}=2\left(\frac{m}{m_P}\right)^2,\qquad m_P=\sqrt{\frac{\hbar c}{G}}\approx2{,}18\cdot10^{-8}\ \text{kg}$$

| Objektum | 2(m/m_P)² |
| --- | --- |
| Elektron | 3,5·10⁻⁴⁵ |
| Proton | 1,2·10⁻³⁸ |
| Nagy molekula (25 000 u) | 7·10⁻³⁰ |
| Planck-tömeg (~22 µg) | 2 |

Kis tömegnél a részecske saját sűrítése ezen a skálán elhanyagolható. A Planck-tömeg körül 1 nagyságrendű lesz: itt egy **pontszerű** részecskénél a kvantumos és a gravitációs hatás már nem választható szét. Ezt a skálát a mai fizika is ismeri.

**Ez nem a hullámtermészet határa.** Korábban itt az állt, hogy a Planck-tömeg felett megszűnik a hullámszerű viselkedés. Ez hibás következtetés volt: egy test tömegközéppontjának anyaghulláma nem a Compton-, hanem a de Broglie-hullámhosszal terjed, λ = h/p, ami a sebességtől is függ. Egy 25 000 u tömegű molekulánál 300 m/s-nál ez kb. 5·10⁻¹⁴ m, egy Planck-tömegű testnél 1 mm/s-nál kb. 3·10⁻²³ m. A nagy testek hullámtermészete ezért nehezen látható, főleg a környezet zavaró hatása (dekoherencia) miatt, de a Planck-tömegnél nincs éles határ. A QSC-nek erre a kérdésre egyelőre nincs saját magyarázata.

## Ellenőrizendő mérési értékek

Az alábbiakat emlékezetből adtam meg, publikálás előtt forrásból ellenőrizni kell: Cassini γ, Gravity Probe B, GW170817, GW170814 polarizáció, Hulse–Taylor-pulzár, MICROSCOPE, N_eff (Planck), Timescape-képletek, Super-Kamiokande protonélettartam, ALPHA-g, a₀ (MOND-gyorsulás), az ősi fekete lyukak engedélyezett tömegablaka, a finomszerkezeti állandó és G időbeli állandóságának korlátai, a foton tömeghatára (10⁻¹⁸ eV), MacCullagh (1839), Grangier–Roger–Aspect (1986), a vákuumenergia-becslés, a 25 000 u tömegű molekulák interferenciája.
