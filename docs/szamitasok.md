# QSC – részletes számítások

[English version](en/calculations.md)

Ez a fájl a [README](../README.hu.md) állításai mögötti számításokat tartalmazza. A numerikus eredmények a [`scripts/`](../scripts/) mappa programjaival reprodukálhatók.

## 1. Gravitáció

### 1.1 A metrika

A kvantumok három tulajdonsága egy tömeg körül: sugárirányú méretarány `u`, változatlan érintőirányú méret, és √u ütemű gerjesztés-átadás (óra). Ebből:

$$ds^2=-u\,c^2dt^2+\frac{dr^2}{u}+r^2d\Omega^2,\qquad u=\frac{\ell}{\ell_\infty}=1-\frac{2GM}{c^2r}$$

Ez pontosan a Schwarzschild-metrika.

### 1.2 Az óra és a méret kapcsolata

Három változatot számoltam végig 40 jegyű pályaintegrálással (`scripts/gravitacio.py`):

| Gerjesztés-átadás üteme | Newtoni vonzás (g / g_Newton) | Merkúr perihélium (″/évszázad) | Fényelhajlás a Nap szélén (″) |
| --- | --- | --- | --- |
| ν ∝ √u | 1,000 | 42,98 | 1,751 |
| ν ∝ u | 2,000 | — | 1,751 |
| ν állandó (csak térbeli összenyomás) | 0 | — | 0,876 |
| Ha a mező ln ℓ, nem ℓ/ℓ∞ | 1,000 | 28,65 | 1,751 |
| Mért érték | 1 | 42,98 ± 0,04 | 1,75 |

A puszta térbeli összenyomás nem okoz esést, és csak fele akkora fényelhajlást ad. Az esést az ütem lassulása okozza.

### 1.3 Honnan jön az 1/r?

| Mechanizmus | Összenyomódás a távolsággal | Eredmény |
| --- | --- | --- |
| Rugalmas kiszorítás | elmozdulás ∝ 1/r², térfogatváltozás a testen kívül 0, nyírás ∝ 1/r³ | kizárva; két ilyen test nem is vonzza egymást (Eshelby) |
| Tömeggel arányos állandósult energiacsere, diffúzióval | ∝ M/r | működik |
| Mezőegyenlet-posztulátum | ∝ M/r | működik, de nem magyaráz |

Állandósult diffúziónál:

$$\nabla^2\delta T=-\frac{q}{\kappa}\;\Rightarrow\;\delta T(r)=\frac{Q}{4\pi\kappa r},\qquad u\propto\frac{1}{T}\;\Rightarrow\;1-u\propto\frac{1}{r}$$

A forráserőnek (Q) a tömeggel kell arányosnak lennie, nem a fényességgel.

## 2. Fény

Izotróp leírásban a kvantumméret és az ütem is (1 − U)-val csökken, ahol U = GM/(c²r). A távolról mért fénysebesség ezek szorzata:

$$\frac{c_{\text{távolról}}}{c}=\frac{\ell}{\ell_\infty}\cdot\frac{\nu}{\nu_\infty}\approx1-2U$$

Schwarzschild-leírásban a sugárirányú sebesség c·(1 − r_s/r), az érintőirányú c·√(1 − r_s/r):

| Hely | Sugárirányban | Érintőirányban |
| --- | --- | --- |
| Nap felszíne | 0,9999958 c | 0,9999979 c |
| Neutroncsillag felszíne | ~0,66 c | ~0,81 c |
| Fotongömb (1,5 r_s) | 0,33 c | 0,58 c |

Rács-diszperzió (a fényre és a gravitációs hullámra ugyanez érvényes, lásd 9.7):

$$v_g\approx c\left(1-\frac{(k\ell)^2}{8}\right)$$

A GRB 090510-ből (31 GeV-es foton, ~0,9 s-on belül, ~2,3·10¹⁷ s utazás) saját becslés szerint ℓ < 4·10⁻²⁶ m.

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

Mivel a nyírási hullám sebessége c (GW170817), az összenyomási hullám fénynél gyorsabb lenne. Ilyen polarizációt nem mérünk, ezért a Vákuum II dinamikusan összenyomhatatlan (ν → 1/2).

Gravity Probe B (poláris pálya, átlagolt):

| Hatás | GR-jóslat | Mért |
| --- | --- | --- |
| Frame dragging | 39,2 mas/év | 37,2 ± 7,2 |
| Geodetikus precesszió | 6606 mas/év | 6602 ± 18 |

## 4. Termodinamika

Sugárzásszerű kvantumra (U = aT⁴V, P = U/3V):

$$dU=-P\,dV\;\Rightarrow\;T\,V^{1/3}=\text{állandó}\;\Rightarrow\;T\propto\frac{1}{\ell}$$

Ha a kvantumok hője gravitál, a korai univerzumban extra sugárzásként jelenne meg. N_eff = 2,99 ± 0,17 alapján (ΔN_eff < 0,3) a kvantumok hőenergiája legfeljebb a fotonokénak kb. 7%-a lehet.

**Hova megy a fény energiája a vöröseltolódásnál?** Egy foton energiája E = hc/λ, és λ a kvantumokkal együtt nyúlik (λ ∝ ℓ), ezért E ∝ 1/ℓ. A standard kozmológiában az elveszett energia kérdése kényes, mert a táguló téridőben nincs globális energiamegmaradás. A QSC-ben van válasz: a fénygáz nyomást gyakorol a kvantumokra (P = U/3V), és munkát végez rajtuk, miközben nőnek:

$$dU_{	ext{fény}}=-P\,dV\;\Rightarrow\;U_{	ext{fény}}\propto V^{-1/3}\proptorac{1}{\ell}$$

Ez pontosan a mért vöröseltolódás és a háttérsugárzás T ∝ 1/ℓ hűlése. Az energia tehát nem vész el, hanem a kvantumok növekedésébe megy át. Ugyanez a törvény adja az ℓ ∝ 1/T szabályt (A6) is.

## 5. Kozmológia

### 5.1 Szupernóva-illesztések

Pantheon+ (1580 szupernóva, z > 0,01, teljes STAT+SYS kovariancia, az abszolút fényesség analitikusan kiintegrálva):

| Modell | Paraméter | Δχ² a ΛCDM-hez |
| --- | --- | --- |
| ΛCDM | Ωm = 0,333 | 0 |
| Falak és üregek (Timescape) | üregarány 0,85 | 6,3 |
| Hatványtörvény, ℓ ∝ t^p | p = 1,402 | 8,5 |
| Kvantumhatárok energiája + anyag (D = 2) | Ωm = 0,15 | 2,4 |
| Ugyanez, Ωm = 0,31 rögzítve | — | 43,5 |
| Egyenletes növekedés, ℓ ∝ t | — | 104 |
| Csak anyag | — | 693 |

A hatványtörvényű változat a korai univerzummal ütközik (a könnyű elemek 16 ezer év alatt keletkeznének, nem 3 perc alatt). A falak–üregek változat a korai univerzumot érintetlenül hagyja.

### 5.2 Az univerzum kora (falak–üregek kép)

| Paraméterek | Falakban mért kor | A tér átlagában |
| --- | --- | --- |
| Üregarány 0,70, H₀ = 61,7 | 14,2 milliárd év | 17,6 milliárd év |
| Üregarány 0,85, H₀ = 67,7 | 14,1 milliárd év | 18,6 milliárd év |
| Üregarány 0,85, H₀ = 73 | 13,0 milliárd év | 17,3 milliárd év |

A Timescape-képleteket (Wiltshire, 2009) emlékezetből írtam fel; a z = 0 határesetet ellenőriztem.

### 5.3 Kvantumméret a múltban

ℓ ∝ 1/T alapján, a mai felső korlátból:

| Korszak | Hőmérséklet | Kvantumméret (legfeljebb) |
| --- | --- | --- |
| Ma | 2,7 K | 4·10⁻²⁶ m |
| Háttérsugárzás felszabadulása | ~3000 K | 4·10⁻²⁹ m |
| Könnyű elemek keletkezése | ~10⁹ K | 1·10⁻³⁴ m |

Ha a kvantum nem lehet kisebb a Planck-hossznál:

$$T_{\max}=2{,}7\,\text{K}\times\frac{4\cdot10^{-26}\,\text{m}}{1{,}6\cdot10^{-35}\,\text{m}}\approx7\cdot10^{9}\,\text{K}$$

azaz a kvantumok legkésőbb ~1 másodperccel a kezdet után jelentek meg.

### 5.4 Méret és kvantumszám

| Mai kvantumméret | Kvantum a látható univerzum sugara mentén | Összesen |
| --- | --- | --- |
| 4·10⁻²⁶ m | ~10⁵² | ~6·10¹⁵⁶ |
| 1,6·10⁻³⁵ m | ~3·10⁶¹ | ~9·10¹⁸⁴ |

## 6. Fekete lyukak

A felszínről induló fény kijutási ideje:

$$t(r)=r+r_s\ln\left(\frac{r}{r_s}-1\right)\;\xrightarrow{\;r\to r_s\;}\;\infty$$

Halványodás:

| Objektum | Vöröseltolódás e-szereződése (2r_s/c) | Fényesség e-szeres csökkenése (3√3·GM/c³) |
| --- | --- | --- |
| 10 naptömeg | 0,20 ms | 0,26 ms |
| 62 naptömeg | 1,2 ms | 1,6 ms |
| Sgr A* | 85 s | 110 s |
| M87* | 1,5 nap | 1,9 nap |

Visszhangok, ha a legkisebb méret aránya ε:

$$\Delta t\approx2\,\frac{r_s}{c}\left(|\ln\varepsilon|-0{,}19\right)$$

| Objektum | ε = 10⁻¹⁰ | ε = 10⁻⁴⁰ | ε a Planck-hosszból |
| --- | --- | --- | --- |
| 10 naptömeg | 0,004 s | 0,018 s | 0,036 s |
| 62 naptömeg | 0,028 s | 0,11 s | 0,23 s |
| 142 naptömeg | 0,064 s | 0,26 s | 0,52 s |
| Sgr A* | 32 perc | 2,2 óra | 4,9 óra |
| M87* | 34 nap | 137 nap | 330 nap |

## 7. Távoli jövő

Egy rácson csak a λ > π·ℓ hullám terjed. A legkorábbi időpontok (mai ℓ = 4·10⁻²⁶ m):

| Esemény | Exponenciális tágulás | Csak anyaggal lassuló tágulás |
| --- | --- | --- |
| A kvantumok elérik a proton méretét | ~410 milliárd év | ~4·10²⁵ év |
| Gamma-sugárzás elnémul | ~520 milliárd év | ~3·10²⁹ év |
| Röntgen elnémul | ~600 milliárd év | ~10³³ év |
| Látható fény elnémul | ~750 milliárd év | ~10³⁸ év |
| Rádió (1 m) elnémul | ~1000 milliárd év | ~3·10⁴⁷ év |

A fekete lyuk párolgásának feltétele:

$$T_{\text{kvantum}}<T_{\text{fekete lyuk}}<\sim8\cdot10^{21}\times T_{\text{kvantum}}$$

| Forgatókönyv (naptömegű fekete lyuk) | Párologni kezd | Leáll | Elpárolog? |
| --- | --- | --- | --- |
| Exponenciális, ℓ ≤ 4·10⁻²⁶ m | ~300 milliárd év | ~900 milliárd évvel később | nem |
| Csak anyag, ℓ ≤ 4·10⁻²⁶ m | ~4·10²¹ év | ~3·10⁵⁴ év | nem |
| Csak anyag, Planck-méretű kvantum | ~4·10²¹ év | ~4·10⁶⁸ év | igen |

## 8. Sötét anyag

**(A) Töltés nélküli csomók.** A közönséges (barionos) anyag mennyiségét a könnyű elemek aránya és a háttérsugárzás egymástól függetlenül kb. 5%-ra rögzíti, a sötét anyag kb. 27% (arány ≈ 5,4). A sötét anyag ezért nem lehet szabad proton, elektron vagy kvark. A kvarkok az első kb. 10 μs után protonokká és neutronokká álltak össze. Töltés nélküli, elég nehéz csomók a háttérsugárzás előtt is léteztek, nincs bennük csavarodás, ezért nem hatnak kölcsön a fénnyel, és stabilak.

**(B) Kvantumméret-hatás.** A galaxisok forgási görbéiben megfigyelt gyorsulási küszöb:

$$a_0\approx1{,}2\cdot10^{-10}\ \text{m/s}^2,\qquad \frac{cH_0}{2\pi}=\frac{3\cdot10^{8}\cdot2{,}27\cdot10^{-18}}{2\pi}\approx1{,}1\cdot10^{-10}\ \text{m/s}^2\quad(H_0=70\ \text{km/s/Mpc})$$

**Miért nem lehet a sötét anyag a kvantumok saját tömege?** Ha minden kvantumnak állandó nyugalmi energiája lenne, kozmikus szinten úgy hígulna, mint az anyag (∝ 1/V). A mért sötétanyag-sűrűséghez (kb. 2,2·10⁻²⁷ kg/m³) egy 4·10⁻²⁶ m-es kvantumnak kb. 10⁻¹⁰³ kg kellene. A galaxisok körül viszont a sötét anyag kb. százezerszer sűrűbb az átlagnál, a kvantumok sűrűsége pedig az összenyomódás miatt csak kb. 10⁻⁶ arányban nő. Halót ez nem tud kialakítani.

**Kizárt jelölt: csillag eredetű fekete lyukak.** A mikrolencsézési mérések a legtöbb tömegtartományban kizárják; tudtommal csak a kisbolygó-tömegű (kb. 10¹⁴–10¹⁹ kg-os) ősi fekete lyukak ablaka nyitott.

## 9. Fény és elektromágnesesség

A fény és a gravitációs hullám ugyanannak a közegnek két rezgési módja: a gravitációs hullám a kvantumok **nyíródásának**, a fény a kvantumok **saját elfordulásának** hulláma. A számítások a [`scripts/elektromagnesesseg.py`](../scripts/elektromagnesesseg.py) programmal ellenőrizhetők.

### 9.1 A közeg

Minden kvantumnak két szabadsági foka van: elmozdulás (**u**) és saját elfordulás (**φ**). Ez a mikropoláris (Cosserat-féle) rugalmas közeg. Izotróp esetben az energiasűrűség:

$$W=\mu\,\varepsilon_{ij}\varepsilon_{ij}+\frac{\lambda}{2}(\operatorname{tr}\varepsilon)^2+\kappa\left|\tfrac12\nabla\times\mathbf u-\boldsymbol\varphi\right|^2+\frac{\gamma}{2}\left|\nabla\times\boldsymbol\varphi\right|^2$$

A mozgási energia ½ρ·u̇² + ½ρj·φ̇², ahol j a kvantum forgási tehetetlensége (nagyjából ℓ²/10). A κ tag azt méri, mennyire fordul el a kvantum a környezete együttes forgásához képest.

### 9.2 Két keresztirányú hullám

A keresztirányú hullámok diszperziós egyenlete:

$$\left[(\mu+\kappa)k^2-\rho\omega^2\right]\left[\gamma k^2+2\kappa-\rho j\omega^2\right]-\kappa^2k^2=0$$

| Ág | k → 0 | κ = 0 esetén | Polarizáció | Megfelel |
| --- | --- | --- | --- | --- |
| Nyírási | ω² ≈ (μ + κ/2)k²/ρ | ω = k√(μ/ρ) | két tenzor-mód, 45°-ra (spin-2) | gravitációs hullám |
| Forgási | ω² → 2κ/(ρj) | ω = k√(γ/(ρj)) | két vektor-mód, 90°-ra (spin-1) | fény |

A polarizációk száma és típusa magától adódik, nem kell külön feltenni.

### 9.3 A11: a kvantumok súrlódás nélkül forognak

Ha κ ≠ 0, a forgási ágnak k = 0-nál frekvenciarése van, vagyis a fotonnak tömege lenne: m_γc² = ħ√(2κ/(ρj)). A mért korlát m_γ < 10⁻¹⁸ eV, ebből:

$$\frac{\kappa}{\rho j}<1{,}2\cdot10^{-6}\ \text{s}^{-2}$$

A kvantum saját forgási skálájához (c²/ℓ²) képest ez legfeljebb 2·10⁻⁷⁴ (ℓ = 4·10⁻²⁶ m), illetve 3·10⁻⁹³ (Planck-hossz). A csatolás tehát pontosan nulla, ezt szimmetriának kell biztosítania: a kvantum energiája nem függhet az elfordulásától, csak attól, ahogy a szomszédaihoz képest örvényszerűen csavarodik. Ez az elektromágnesesség **mértékszimmetriája**.

Ugyanez a feltétel magyarázza, hogy a forgó, semleges égitesteknek nincs saját mágneses terük. A forgó test a kvantumok együttes elfordulását (½∇×**u**, frame dragging) kelti, és κ = 0 mellett ez nem forgatja meg a kvantumok saját elfordulását (**φ**).

### 9.4 A Maxwell-egyenletek

κ = 0 mellett a forgási rész Lagrange-függvénye:

$$L=\tfrac12\rho j\,\dot{\boldsymbol\varphi}^2-\tfrac12\gamma\,(\nabla\times\boldsymbol\varphi)^2$$

Ez pontosan az elektromágneses tér ½(ε₀E² − B²/μ₀) Lagrange-függvénye, ha

$$\mathbf E\propto-\dot{\boldsymbol\varphi},\qquad \mathbf B\propto\nabla\times\boldsymbol\varphi$$

Ebből ∇·**B** = 0 és ∇×**E** = −∂**B**/∂t azonosan teljesül, a mozgásegyenlet pedig ∇×**B** = (1/c²)∂**E**/∂t. A Gauss-törvény forrásai a csomók (A10). Ez MacCullagh 1839-es „forgásra rugalmas éter” eredménye, a térkvantumokra alkalmazva.

Szemléletesen: egy töltés körül a kvantumok egyenletesen forognak (elektromos tér), a mágneses tér pedig ott van, ahol ez a forgás örvényt alkot.

### 9.5 A12: egyforma sebesség

$$c_{\text{GW}}^2=\frac{\mu}{\rho},\qquad c_{\text{fény}}^2=\frac{\gamma}{\rho j}$$

A GW170817 szerint a kettő 10⁻¹⁵-en belül egyenlő. Ez akkor teljesül magától, ha **a közeg tehetetlensége a saját rugalmas energiájából jön**: ρ = μ/c² és ρj = γ/c². Ekkor:

- mindkét sebesség pontosan c,
- ℓ kiesik, így a kvantumok növekedése nem változtatja meg a fénysebességet,
- sűrített térben mindkét hullám ugyanúgy lassul és hajlik (azonos Shapiro-késés).

### 9.6 A13: E = hf

A diszkrét tér önmagában nem ad adagos energiát: egy klasszikus rácson a rezgések amplitúdója folytonos. A kvantumok forgásának diszkrétsége viszont igen. Körkörösen poláros hullámnál a klasszikus elektrodinamikában

$$\frac{\text{energia}}{\text{perdület}}=\omega$$

Ha a térkvantum forgása (perdülete) csak ħ egységekben változhat, akkor egy adag energiája

$$E=\hbar\omega=hf$$

Ez a Planck–Einstein-összefüggés, és a foton spinje ħ. Az egyfoton-kísérletekben (Grangier–Roger–Aspect, 1986) egy adagot csak egyetlen detektor (csomó) nyelhet el, ezért soha nem kattan egyszerre két detektor. A Planck-állandó jelentése a QSC-ben: **egy térkvantum legkisebb forgásegysége.**

### 9.7 Következmények

1. **Mágneses monopólusok.** Az elfordulás szög, 360° után visszatér önmagába. Az ilyen „körbeérő” mezőkben a töltésnek kvantáltnak kell lennie (Dirac-feltétel: e·g = n·h), és léteznie kell magányos mágneses pólusnak (Polyakov). A QSC-ben ez egy csavarodási csomó. Eddig nem találták (MoEDAL, IceCube), tehát nehéz és ritka lehet.
2. **Közös rácskorrekció.** A fény és a gravitációs hullám ugyanazon a rácson fut: v ≈ c(1 − (kℓ)²/8), ugyanazzal az ℓ-lel, és csak páros hatványokban. Lineáris (első rendű) sebességfüggés nincs.

## 10. Vákuumenergia

A kvantumtérelmélet szerint a vákuum energiasűrűsége Planck-hosszú levágással ~ħc/ℓ_P⁴ ≈ 5·10¹¹³ J/m³. A mért sötétenergia-sűrűség ~5·10⁻¹⁰ J/m³, az eltérés ~10¹²³-szoros. Ez a fizika legnagyobb ismert ellentmondása.

A QSC-ben a gravitáció a kvantumok összenyomódásának *különbségét* követi (A4). Az egyenletes vákuumenergia mindenhol egyforma, ezért nem sűrít semmit, és nem gravitál. Hasonló gondolat a mainstreamben is megjelent (unimoduláris gravitáció). Következmény: a gyorsuló tágulást nem a vákuumenergia okozza, hanem a falak és üregek eltérő óraüteme (5. fejezet).

## 11. A mikro- és makrovilág határa

Egy m tömegű részecske a saját kvantumos méretén (Compton-hullámhossz, ħ/mc) ennyire sűríti a kvantumokat:

$$\delta u=\frac{2Gm}{c^2}\cdot\frac{mc}{\hbar}=2\left(\frac{m}{m_P}\right)^2,\qquad m_P=\sqrt{\frac{\hbar c}{G}}\approx2{,}18\cdot10^{-8}\ \text{kg}$$

| Objektum | 2(m/m_P)² |
| --- | --- |
| Elektron | 3,5·10⁻⁴⁵ |
| Proton | 1,2·10⁻³⁸ |
| Nagy molekula (25 000 u) | 7·10⁻³⁰ |
| Planck-tömeg (~22 µg) | 2 |

Kis tömegnél a sűrítés észrevehetetlen, a hullámszerű viselkedés uralkodik. A Planck-tömeg felett a test Compton-hullámhossza kisebb egyetlen (Planck-méretű) kvantumnál, így a hullámtermészete nem jelenhet meg a rácson, és csak a sűrítés (gravitáció) számít. A QSC tehát ugyanazt a határt adja, amelyet a mai fizika ismer.

## Ellenőrizendő mérési értékek

Az alábbiakat emlékezetből adtam meg, publikálás előtt forrásból ellenőrizni kell: Cassini γ, Gravity Probe B, GW170817, GW170814 polarizáció, Hulse–Taylor-pulzár, MICROSCOPE, N_eff (Planck), GRB 090510, Timescape-képletek, Super-Kamiokande protonélettartam, ALPHA-g, a₀ (MOND-gyorsulás), az ősi fekete lyukak engedélyezett tömegablaka, a finomszerkezeti állandó és G időbeli állandóságának korlátai, a foton tömeghatára (10⁻¹⁸ eV), MacCullagh (1839), Grangier–Roger–Aspect (1986), a vákuumenergia-becslés.
