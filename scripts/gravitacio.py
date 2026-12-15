from mpmath import mp, mpf, quad, sqrt, cos, sin, pi, findroot
mp.dps=40
rs=mpf('2953.25')          # Sun Schwarzschild radius [m]
a=mpf('5.7909050e10'); e=mpf('0.205630')
rp=a*(1-e); ra=a*(1+e)
orbits_per_century=mpf(36525)/mpf('87.9691')
ARC=180*3600/pi
models={
 'QSC: ora ~ sqrt(u)': (lambda r:1-rs/r, lambda r:1/(1-rs/r)),
 'ora ~ u':   (lambda r:(1-rs/r)**2, lambda r:mpf(1)),
 'csak meret, ora allando':  (lambda r:mpf(1), lambda r:1/(1-rs/r)),
}
def perihelion(A,B):
    # E^2/A(r) - h^2/r^2 = 1 at rp, ra  -> solve linear for X=E^2, Y=h^2
    a11,a12=1/A(rp),-1/rp**2; a21,a22=1/A(ra),-1/ra**2
    det=a11*a22-a12*a21
    X=(a22-a12)/det; Y=(a11-a21)/det
    if Y<=0: return None
    m=(rp+ra)/2; d=(ra-rp)/2
    def f(ch):
        r=m-d*cos(ch); dr=d*sin(ch)
        val=(X/A(r)-1-Y/r**2)/(Y*B(r))
        return dr/(r**2*sqrt(val))
    dphi=2*quad(f,[0,pi/2,pi])
    return (dphi-2*pi)*ARC*orbits_per_century
def deflection(A,B,R=mpf('6.957e8')):
    # null: (dr/dphi)^2 = r^4/B * (1/(A b^2) - 1/r^2); closest approach r0=R
    b2=R**2/A(R)
    def f(t):  # r = R/ t, t in (0,1]
        r=R/t
        val=(1/(A(r)*b2)-1/r**2)/B(r)
        return (R/t**2)/(r**2*sqrt(val))
    phi=2*quad(f,[0,0.5,0.9,0.99,1])
    return (phi-pi)*ARC
for k,(A,B) in models.items():
    try:
        p=perihelion(A,B); p=float(p.real) if abs(p.imag)<1e-20 else "nincs kotott palya"
    except Exception as ex: p="hiba"
    print(k, ' perihel ["/evszazad]:', p, ' fenyelhajlas ["]:', float(deflection(A,B)))
# Newtonian acceleration check: g = c^2/2 * dA/dr
G=6.674e-11;M=1.989e30;c=2.998e8;r=1.496e11
for k,(A,B) in models.items():
    h=mpf(1)
    dA=(A(r+h)-A(r-h))/(2*h)
    print(k,' g/g_Newton =', float(c**2/2*dA/(G*M/r**2)))
from mpmath import exp
print('--- ha a mezo ln(l), nem l/l_inf: l/l_inf = exp(-rs/r)')
A=lambda r: exp(-rs/r); B=lambda r: exp(rs/r)
print('perihel', perihelion(A,B), 'elhajlas', deflection(A,B))
