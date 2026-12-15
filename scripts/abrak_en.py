"""Creates the English versions of the figures (abrak/en/) from the Hungarian SVGs."""
import os, glob
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(HERE,'..','abrak'); DST=os.path.join(SRC,'en')
T={
'(frame dragging, Lense–Thirring-precesszió)':'(frame dragging, Lense–Thirring precession)',
'(sugárirányban lapuló kvantumok)':'(quanta flattened in the radial direction)',
'(összenyomott kvantumok, lassú gerjesztés-átadás)':'(compressed quanta, slow excitation transfer)',
'A csavarodás 1/r³ szerint gyengül: távolabb a háló szinte egyenes':'The twist falls off as 1/r³: farther out the mesh is almost straight',
'A fény kijut, de egyre jobban megnyúlik: ezért sötét, nem azért, mert elnyelődik.':'Light escapes but is stretched more and more: it is dark for this reason, not because it is absorbed.',
'A kvantum a saját hőjét a növekedésére fordítja (adiabatikus folyamat)':'A quantum spends its own heat on growing (adiabatic process)',
'A kvantumok hagymahéjszerűen a felszínre lapulnak; a vastagságuk a nullához tart, de sosem nulla.':'Quanta flatten onto the surface like onion layers; their thickness tends to zero but never reaches it.',
'A töltés a csavarodások száma: csak egész lehet, és bármely zárt felületen átmenő összege ugyanannyi (Gauss-törvény).':'Charge is the number of twists: it can only be an integer, and its flux through any closed surface is the same (Gauss law).',
'Az anyag (falak) nem követi a növekedést: ott lassabb az óra, az üregekben gyorsabb.':'Matter (walls) does not follow the growth: clocks run slower there and faster in the voids.',
'Ha van legkisebb kvantumméret: gravitációshullám-visszhang 0,04–0,5 s késéssel (csillagtömegű fekete lyuk).':'If there is a minimum quantum size: gravitational-wave echoes delayed by 0.04–0.5 s (stellar-mass black hole).',
'Keringő pár: a hullám kifelé haladva a kvantumokat felváltva':'Orbiting pair: as the wave travels outward it alternately',
'Két kor: a falakban kb. 13–15, a tér átlagában kb. 17–19 milliárd év.':'Two ages: about 13–15 billion years in the walls, about 17–19 billion years averaged over space.',
'Sorban elnémul a gamma-, röntgen-, látható és rádiósugárzás. A fekete lyukak párolgása is leállhat.':'Gamma, X-ray, visible and radio radiation fall silent in turn. Black-hole evaporation may stop too.',
'Távoli jövő: befagyott, belül működő anyag-szigetek egy hideg, óriási kvantumokból álló térben.':'Far future: frozen islands of matter, still working inside, in a cold space of huge quanta.',
'a csomók kioldják egymást: a tárolt':'the knots untie each other: the stored',
'a fény a sűrűbb kvantumok felé hajlik':'light bends towards the denser quanta',
'a háttérsugárzás hullámhossza a kvantumokkal együtt nő: mindig terjed':'the background radiation wavelength grows with the quanta: it always propagates',
'a kő a lassabb ütemű oldal felé indul':'the stone starts moving towards the slower side',
'a kő belső rezgése (mc²/h):':'internal oscillation of the stone (mc²/h):',
'a test felőli oldalon sűrűbb, lassabb':'denser and slower on the side facing the body',
'antianyag (− csavarodás)':'antimatter (− twist)',
'anyag (+ csavarodás)':'matter (+ twist)',
'anyag = a közeg sűrű, csavart csomója':'matter = a dense, twisted knot of the medium',
'befelé egyre vékonyabb rétegek':'layers ever thinner towards the body',
'dU = −P·dV   →   T·ℓ = állandó   →   ℓ ∝ 1/T':'dU = −P·dV   →   T·ℓ = const   →   ℓ ∝ 1/T',
'deformációs energia (E = mc²) hullámként távozik':'deformation energy (E = mc²) leaves as waves',
'egyre nagyobb hullámhossz':'ever longer wavelength',
'fal':'wall',
'g = −(c²/2)·∇ ln u,  ütem ∝ √u  →  g = GM/r²':'g = −(c²/2)·∇ ln u,  rate ∝ √u  →  g = GM/r²',
'helyben mindig c: a vonalzó és az óra is ugyanannyit rövidül és lassul':'locally always c: rulers and clocks shrink and slow by the same amount',
'korai univerzum: kicsi, forró kvantumok':'early universe: small, hot quanta',
'később: ugyanannyi, de nagyobb kvantum':'later: the same number of larger quanta',
'nagy test':'large body',
'nincs minden irányban egyforma „lélegző” hullám: azt a mérések kizárják':'no isotropic "breathing" wave: measurements rule it out',
'rövid hullám: nem fér el a kvantumok között':'short wave: does not fit between the quanta',
'tömeg nélkül':'without mass',
'ugyanez a háttérsugárzás mért hűlése: T ∝ (1+z)':'the same as the measured cooling of the background radiation: T ∝ (1+z)',
'vízszintesen nyújtja és függőlegesen lapítja, majd fordítva (+ polarizáció)':'stretches the quanta horizontally and squeezes them vertically, then the reverse (+ polarization)',
'és lassul (Nap szélén 1,751″)':'and slows down (1.751″ at the Sun’s limb)',
'üreg':'void','meleg':'warm','átmeneti':'transitional','hideg':'cold',
'A tér termodinamikája':'Thermodynamics of space','Anyag és antianyag':'Matter and antimatter',
'Anyagmentes tér (Vákuum II)':'Empty space (Vacuum II)','Fekete lyuk':'Black hole','Forgó test':'Rotating body',
'Fény egy test mellett':'Light passing a body','Gravitációs hullám':'Gravitational wave','Kozmikus tágulás':'Cosmic expansion',
'Miért esik a kő':'Why a stone falls','Nyugalomban lévő test':'Body at rest','Távoli jövő':'Far future',
}
os.makedirs(DST,exist_ok=True)
for f in glob.glob(os.path.join(SRC,'*.svg')):
    s=open(f,encoding='utf-8').read()
    for hu,en in sorted(T.items(),key=lambda kv:-len(kv[0])):
        s=s.replace('>'+hu+'<','>'+en+'<')
    open(os.path.join(DST,os.path.basename(f)),'w',encoding='utf-8').write(s)
print('ok')
