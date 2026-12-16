# Szkriptek

| Fájl | Mit számol |
| --- | --- |
| `gravitacio.py` | Merkúr-perihélium és fényelhajlás a különböző óra–méret összefüggésekre (40 jegyű integrálás) |
| `szupernova.py` | Pantheon+ illesztések: ΛCDM, falak–üregek (Timescape), hatványtörvény, egyenletes növekedés |
| `elektromagnesesseg.py` | Fény mint forgási hullám: a két hullámág, a foton tömegéből adódó korlát, a Maxwell-azonosságok, E = ħω, a mikro–makro határ és a vákuumenergia |
| `abrak.py` | Az `abrak/` mappa SVG-ábráinak újragenerálása |
| `abrak_en.py` | Az ábrák angol változata (`abrak/en/`) |

A szupernóva-adatok letöltése:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/PantheonPlusSH0ES/DataRelease.git
cd DataRelease && git sparse-checkout set "Pantheon+_Data/4_DISTANCES_AND_COVAR" && cd ..
python scripts/szupernova.py "DataRelease/Pantheon+_Data/4_DISTANCES_AND_COVAR"
```

Szükséges csomagok: `mpmath numpy scipy pandas sympy`.
