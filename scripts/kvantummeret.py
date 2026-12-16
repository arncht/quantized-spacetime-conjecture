"""QSC – mit tudunk a térkvantum mai méretéről (l0), és mi következik belőle.

1. Fénykésés: a gammakitörések csak az eta*l0^2 szorzatot korlátozzák, v/c = 1 - eta (k l)^2 alakban.
   A cikkek képlete v/c = 1 - (3/2)(E/E_QG2)^2, állandó E_QG2-vel; a QSC-ben l = l0/(1+z),
   ezért k*l az út során állandó, és a késés integrálja más. Az eta-t a QSC nem adja meg.
2. Alsó korlát: l*T = állandó (A6) és l >= l_min, ha a kvantumok már T hőmérsékleten léteztek (A10).
3. Nagyságrendi felső becslés: ha a lambda0 < pi*l hullám nem terjed, az észlelt legnagyobb energiájú foton korlátoz.
A korai idők a standard hőtörténetből, a távoli jövő ismert tágulási esetekből jön, nem a QSC-ből.
"""
from math import asinh, pi, sqrt

C, G, HBAR, KB = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.380649e-23
HC_GEV = 1.973269804e-16            # hbar c [GeV m]
LP, T0, MSUN, YR, MPC = 1.616255e-35, 2.7255, 1.98841e30, 3.15576e7, 3.0857e22
H0, OM = 67.7e3 / MPC, 0.31

def integral(p, z, n=20000):
    h = z / n
    return sum((1 + (i + .5) * h)**p / sqrt(OM * (1 + (i + .5) * h)**3 + 1 - OM) for i in range(n)) * h

def eta_l2(eqg2, z):
    """eta*l0^2 felső korlátja [m^2], növekvő kvantumokkal"""
    return 1.5 * (HC_GEV / eqg2)**2 * integral(2, z) / integral(0, z)

def lower(T, lmin=LP): return lmin * T / T0

lo_bbn, lo_p = lower(1e9), lower(1.8e12)
print('1. Fénykésés (négyzetes, lassabb nagy energiájú fény, 95%)')
for name, e, z in (('GRB 090510, Fermi 2013', 1.3e11, .903), ('GRB 221009A, LHAASO 2024', 6.9e11, .151),
                   ('GRB 221009A, Hua 2026', 1.37e12, .151)):
    q = eta_l2(e, z)
    print(f'  {name:26s} eta*l0^2 < {q:.2g} m^2 | eta = 1/8 esetén l0 < {sqrt(8*q):.2g} m'
          f' | a protonkori alsó korláthoz eta < {q/lo_p**2:.1g}')

print('\n2. Alsó korlát, l_min = Planck-hossz')
print(f'  könnyű elemek (1e9 K): l0 > {lo_bbn:.2g} m | protonok (1.8e12 K, ~155 MeV): l0 > {lo_p:.3g} m')
mev = KB * 1.8e12 / 1.602176634e-13
print(f'  ez a hőmérséklet a standard hőtörténetben ~{2.42/sqrt(61.75)/mev**2*1e6:.0f}-{2.42/sqrt(17.25)/mev**2*1e6:.0f} mikroszekundumnál')

E_PEV = 1.4e6                        # LHAASO 2021 [GeV]
hi = 2 * pi * HC_GEV / E_PEV / pi
print(f'\n3. 1,4 PeV-es foton: lambda0 = {hi*pi:.2g} m  =>  nagyságrendileg l0 < {hi:.2g} m')

HL = H0 * sqrt(1 - OM)
t_exp = lambda a: 2 / (3 * HL) * asinh(a**1.5 * sqrt((1 - OM) / OM)) / YR
t_mat = lambda a: 13.8e9 * a**1.5
TBH = HBAR * C**3 / (8 * pi * G * MSUN * KB)
for l0 in (lo_p, hi):
    n = 4.4e26 / l0
    print(f'\nl0 = {l0:.2g} m: kvantum a látható univerzum sugara mentén {n:.1g}, összesen {4/3*pi*n**3:.1g};'
          f' sötét anyaghoz kellő kvantumtömeg {2.2e-27*l0**3:.1g} kg')
    print('  Távoli jövő: exponenciális | csak anyag')
    for name, lam in (('proton mérete', .84e-15), ('gamma', 1e-12 / pi), ('röntgen', 1e-10 / pi),
                      ('látható', 5e-7 / pi), ('rádió 1 m', 1 / pi)):
        print(f'    {name:14s} {t_exp(lam/l0)/1e9:.0f} milliárd év | {t_mat(lam/l0):.1g} év')
    a1, a2 = T0 / TBH, 2 * HBAR * C / (4.965 * KB * TBH) / l0
    print(f'    naptömegű fekete lyuk: T arány {a2/a1:.1g}; kezdet {t_exp(a1)/1e9:.0f} milliárd | {t_mat(a1):.1g} év;'
          f' leáll {(t_exp(a2)-t_exp(a1))/1e9:.0f} milliárd évvel később | {t_mat(a2):.1g} év')
print(f'Teljes párolgás ideje: {5120*pi*G**2*MSUN**3/(HBAR*C**4)/YR:.1g} év')
