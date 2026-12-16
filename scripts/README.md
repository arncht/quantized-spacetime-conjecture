# Szkriptek

| Fájl | Mit számol |
| --- | --- |
| `gravitacio.py` | Merkúr-perihélium, fényelhajlás és a többféle gyorsulás a különböző óra–méret összefüggésekre (40 jegyű integrálás) |
| `fekete_lyuk.py` | Fekete lyukas idők nem forgó testre: teknőckoordináta, fénykijutás, szabadesés, halványodás, visszhangok |
| `kvantummeret.py` | Az η·ℓ₀² korlátja gammakitörésekből, a kvantumméret alsó korlátja a korai univerzumból, durva felső becslés az 1,4 PeV-es fotonból; a távoli jövő időpontjai |
| `szupernova.py` | Pantheon+ illesztések: ΛCDM, falak–üregek (Timescape), hatványtörvény, kvantumhatárok energiája (D = 2), egyenletes növekedés, csak anyag |
| `elektromagnesesseg.py` | Fény mint forgási hullám: a mozgásegyenletek és a hat módus az energiafüggvényből, a foton tömegéből adódó korlát, a Maxwell-azonosságok, az energia/perdület = ω arány, a nyírási hullám polarizációja, a részecskék saját gravitációjának skálája és a vákuumenergia |
| `abrak.py` | Az `abrak/` mappa SVG-ábráinak újragenerálása |
| `abrak_en.py` | Az ábrák angol változata (`abrak/en/`) |

A szupernóva-adatok letöltése:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/PantheonPlusSH0ES/DataRelease.git
cd DataRelease && git sparse-checkout set "Pantheon+_Data/4_DISTANCES_AND_COVAR" && cd ..
python scripts/szupernova.py "DataRelease/Pantheon+_Data/4_DISTANCES_AND_COVAR"
```

Szükséges csomagok: `mpmath numpy scipy pandas sympy`.
