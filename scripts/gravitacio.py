"""QSC – pályák, fényelhajlás és gyorsulások a ds^2 = -A c^2 dt^2 + B dr^2 + r^2 dOmega^2 metrikában.

A metrika bemenő feltevés, nem a közeg mozgásegyenleteiből származik.
r: területi (Schwarzschild-) sugár, t: a távoli megfigyelő órája.
Az óra üteme sqrt(A), a sugárirányú kvantumméret 1/sqrt(B).
"""
from mpmath import mp, mpf, quad, sqrt, cos, sin, pi, exp, diff, linspace
mp.dps = 40
rs = mpf('2953.25')                 # a Nap Schwarzschild-sugara [m]
c = mpf('299792458'); GM = rs*c**2/2
a = mpf('5.7909050e10'); e = mpf('0.205630')
rp = a*(1-e); ra = a*(1+e)
orbits_per_century = mpf(36525)/mpf('87.9691')
ARC = 180*3600/pi
Rsun = mpf('6.957e8')
u = lambda r: 1-rs/r
x = lambda r: rs/(2*r)
one = lambda r: mpf(1)
models = {
    'ora ~ sqrt(u), meret ~ sqrt(u)  [QSC]': (u, lambda r: 1/u(r)),
    'ora ~ u, meret valtozatlan':            (lambda r: u(r)**2, one),
    'ora ~ u, meret ~ sqrt(u)':              (lambda r: u(r)**2, lambda r: 1/u(r)),
    'ora allando, meret ~ sqrt(u)':          (one, lambda r: 1/u(r)),
    'u = exp(-rs/r)':                        (lambda r: exp(-rs/r), lambda r: exp(rs/r)),
    'hodiffuzio: sqrt(u) = 1/(1+GM/c^2r)':   (lambda r: (1+x(r))**-2, lambda r: (1+x(r))**2),
}

def perihelion(A, B):
    """Perihélium-elfordulás ["/évszázad] a Merkúr pályaalakjával és keringésszámával.
    E^2/A - h^2/r^2 = 1 a két fordulópontban; integrálás 1/r szerint, így nincs szinguláris végpont."""
    a11, a12, a21, a22 = 1/A(rp), -1/rp**2, 1/A(ra), -1/ra**2
    det = a11*a22-a12*a21
    X = (a22-a12)/det; Y = (a11-a21)/det
    if Y <= 0: return None          # nincs vonzás, nincs kötött pálya
    s = (1/rp+1/ra)/2; d = (1/rp-1/ra)/2
    def f(ch):
        w = s+d*cos(ch); r = 1/w
        return d*sin(ch)/sqrt(((X/A(r)-1)/Y-w**2)/B(r))
    dphi = 2*quad(f, linspace(0, pi, 9), method='gauss-legendre')
    return float((dphi-2*pi)*ARC*orbits_per_century)

def deflection(A, B, R=Rsun):
    """Fényelhajlás ["], legkisebb távolság R."""
    def f(q):
        w = sin(q)/R; r = 1/w
        return cos(q)/R/sqrt((A(R)/(R**2*A(r))-w**2)/B(r))
    return float((2*quad(f, [0, pi/4, pi/2], method='gauss-legendre')-pi)*ARC)

def accelerations(A, B, r):
    """Nyugalomból induló, illetve nyugvó test gyorsulása r-ben, GM/r^2 egységben."""
    dA = diff(A, r); gN = GM/r**2
    coord = c**2*dA/(2*B(r))                       # |d2r/dt2|, távoli óra
    proper = c**2*dA/(2*A(r)*sqrt(B(r)))           # helyi gyorsulásmérő
    return coord/gN, proper/gN, sqrt(A(r))*proper/gN   # utolsó: vöröseltolódással súlyozott

if __name__ == '__main__':
    print('Modell | g/g_Newton (gyenge ter) | Merkur ["/evszazad] | fenyelhajlas ["]')
    for k, (A, B) in models.items():
        p = perihelion(A, B)
        g = accelerations(A, B, mpf('1.496e11'))[2]
        print(f'{k:38s} {float(g):.4f}  {"nincs kotott palya" if p is None else f"{p:.2f}"}  {deflection(A, B):.3f}')
    print('\nGyorsulasok a QSC-metrikaban, GM/r^2 egysegben (koordinata d2r/dt2 | helyi | voroseltolodassal sulyozott)')
    A, B = models['ora ~ sqrt(u), meret ~ sqrt(u)  [QSC]']
    for n, r in (('Nap felszine', Rsun), ('r = 3 rs', 3*rs), ('r = 1.5 rs', 1.5*rs)):
        print(f'  {n:13s}', ' | '.join(f'{float(v):.7f}' for v in accelerations(A, B, r)))
