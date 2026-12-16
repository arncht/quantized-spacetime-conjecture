"""QSC – fekete lyukas idők: fénykijutás, szabadesés, halványodás, visszhang (nem forgó test).

A külső tér Schwarzschild-metrikája és a horizont nélküli, visszaverő felszín is feltevés.
u_min: az u = 1 - rs/r értéke a feltételezett felszínen. A kvantumok sugárirányú
méretaránya sqrt(u), ezért legkisebb méretre u_min = (l_min/l_inf)^2.
"""
from math import log, sqrt
import sympy as sp

G, c, MSUN, LP = 6.6743e-11, 2.99792458e8, 1.98841e30, 1.616255e-35
L_INF = 1.07e-23                                   # a mai kvantumméret ALSÓ korlátja [m] (A6, A10), lásd kvantummeret.py

# r* a c dt = dr/u egyenlet megoldása?
r, rs_ = sp.symbols('r r_s', positive=True)
tort = r + rs_*sp.log(r/rs_ - 1)
print('dr*/dr - 1/u =', sp.simplify(sp.diff(tort, r) - 1/(1 - rs_/r)))

def tortoise(x): return x + log(x - 1)             # r*/rs, x = r/rs
def light_time(rs, x1, x2): return rs/c*(tortoise(x2) - tortoise(x1))
def echo(rs, umin):
    """Oda-vissza út a fénygömb (1,5 rs) és a felszín között, távoli órával."""
    # x0 = 1/(1-umin), x0 - 1 = umin/(1-umin); a logaritmust közvetlenül írjuk, hogy kis umin-nél is pontos legyen
    return 2*rs/c*(tortoise(1.5) - 1/(1 - umin) - log(umin/(1 - umin)))

def fmt(t):
    for unit, s in (('nap', 86400), ('ora', 3600), ('perc', 60)):
        if t >= s: return f'{t/s:.3g} {unit}'
    return f'{t:.3g} s' if t >= 1e-2 else f'{t*1e3:.3g} ms'

print('\nFény ideje r -> 3 rs, 10 naptömeg (távoli óra):')
rs = 2*G*10*MSUN/c**2
for d in (1e-1, 1e-5, 1e-10): print(f'  r = rs(1+{d:g}): {fmt(light_time(rs, 1+d, 3))}')
print('Szabadesés 3 rs -> rs a beeső test saját órájával (végtelenből ejtve):', fmt(2*rs/(3*c)*(3**1.5-1)))

umin_qsc = (LP/L_INF)**2
print(f'\nl_min = Planck-hossz, l_inf = {L_INF:g} m  =>  u_min = {umin_qsc:.2g}')
print('Objektum | 2rs/c | 3sqrt3 GM/c^3 | visszhang: u_min=1e-10 | 1e-40 | QSC legalabb | (lP/rs)^2')
for n, m in (('10 naptomeg', 10), ('62 naptomeg', 62), ('142 naptomeg', 142), ('Sgr A*', 4.3e6), ('M87*', 6.5e9)):
    rs = 2*G*m*MSUN/c**2
    print(f'  {n:13s}', ' | '.join(map(fmt, (2*rs/c, 1.5*sqrt(3)*rs/c, echo(rs, 1e-10), echo(rs, 1e-40),
                                             echo(rs, umin_qsc), echo(rs, (LP/rs)**2)))))
