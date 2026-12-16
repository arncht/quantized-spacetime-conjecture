"""QSC – fény és elektromágnesesség a térkvantumok forgásából.

Ellenőrzi:
1. a mikropoláris (Cosserat) közeg módusait, a mozgásegyenleteket az energiafüggvényből származtatva,
2. a forgási csatolás (kappa) felső korlátját a foton tömeghatárából,
3. hogy E = -dphi/dt, B = rot phi mellett két Maxwell-egyenlet azonosan teljesül,
4. a körkörösen poláros hullám energia/perdület = omega arányát a QSC Lagrange-függvényéből,
5. hogy a nyírási hullámnak nincs spin-2 (+, ×) torzulása,
6. a részecske saját gravitációjának skáláját: a részecske saját sűrítése a Compton-hullámhosszán.
"""
import sympy as sp
from sympy.calculus.euler import euler_equations

# 1. Mozgásegyenletek és diszperzió, közvetlenül az L = T - W függvényből
t, x, y, z = sp.symbols("t x y z", real=True)
X = (x, y, z)
curl = lambda F: sp.Matrix([sp.diff(F[2], X[1]) - sp.diff(F[1], X[2]),
                            sp.diff(F[0], X[2]) - sp.diff(F[2], X[0]),
                            sp.diff(F[1], X[0]) - sp.diff(F[0], X[1])])
div = lambda F: sum(sp.diff(F[i], X[i]) for i in range(3))
w2, k, rho, j, mu, lam, kap, gam = sp.symbols("omega2 k rho j mu lambda kappa gamma", positive=True)
U = sp.Matrix([sp.Function(f"u{i}")(t, x, y, z) for i in range(3)])
phi = sp.Matrix([sp.Function(f"phi{i}")(t, x, y, z) for i in range(3)])
strain = sp.Matrix(3, 3, lambda m, n: (sp.diff(U[m], X[n]) + sp.diff(U[n], X[m])) / 2)
rel = curl(U) / 2 - phi
W = (mu * sum(q**2 for q in strain) + lam / 2 * strain.trace()**2
     + kap * rel.dot(rel) + gam / 2 * curl(phi).dot(curl(phi)))
T = rho / 2 * sp.diff(U, t).dot(sp.diff(U, t)) + rho * j / 2 * sp.diff(phi, t).dot(sp.diff(phi, t))
eqs = euler_equations(sp.expand(T - W), list(U) + list(phi), [t, x, y, z])
amp = sp.symbols("a0:6")
wave = sp.exp(sp.I * (k * z - sp.sqrt(w2) * t))
plane = {f: q * wave for f, q in zip(list(U) + list(phi), amp)}
M = sp.Matrix([[sp.diff(sp.expand(sp.simplify(q.lhs.subs(plane).doit() / wave)), A) for A in amp] for q in eqs])
D = ((mu + kap / 2) * k**2 - rho * w2) * (gam * k**2 + 2 * kap - rho * j * w2) - kap**2 * k**2
full = ((lam + 2 * mu) * k**2 - rho * w2) * (2 * kap - rho * j * w2) * D**2
print("1. Mind a hat módus az L-ből: det M - szorzatalak =", sp.simplify(sp.expand(M.det() - full)))
print("   longitudinális u: omega^2 = (lambda + 2 mu) k^2/rho | longitudinális phi: omega^2 = 2 kappa/(rho j)")
sol = sp.solve(D, w2)
print("   keresztirányú ágak (mindkettő kétszer):")
for s in sol:
    print("   k -> 0:", sp.simplify(s.subs(k, 0)))
print("   kappa = 0:", sp.solve(D.subs(kap, 0), w2), " (nyírás: mu/rho, forgás: gamma/(rho j))")
ac = [s for s in sol if sp.simplify(s.subs(k, 0)) == 0][0]
print("   nyírási ág kis k-ra:", sp.simplify(sp.series(ac, k, 0, 3).removeO()))
op = [s for s in sol if s != ac][0]
print("   nagy k: nyírási és forgási omega^2/k^2 ->", [sp.simplify(sp.limit(s.subs(
    {mu: 3, kap: 2, gam: 5, rho: 1, j: 1}) / k**2, k, sp.oo)) for s in (ac, op)],
    "(mu=3, kappa=2, gamma=5, rho=j=1: mu+kappa/2=4 és gamma/j=5)")

# 2. A kappa korlátja
hbar_eVs, c = 6.582119569e-16, 2.99792458e8
m_gamma_eV = 1e-18
omega_max = m_gamma_eV / hbar_eVs
bound = omega_max**2 / 2
print("\n2. Foton tömege < 1e-18 eV  =>  kappa/(rho j) <", f"{bound:.2e}", "1/s^2")
for name, ell in [("mai alsó korlát", 1.07e-23), ("Planck-hossz", 1.616e-35)]:
    nat = c**2 / ell**2
    print(f"   {name}: c^2/l^2 = {nat:.2e} 1/s^2, arány < {bound/nat:.1e}")

# 3. Maxwell-azonosságok
E = -sp.diff(phi, t)
B = curl(phi)
print("\n3. div B =", sp.simplify(div(B)), "| rot E + dB/dt =",
      list(sp.simplify(curl(E) + sp.diff(B, t))))

# 4. Körkörösen poláros hullám: energia / perdület, a QSC Lagrange-függvényéből
#    L = rho j/2 * phidot^2 - gamma/2 * |rot phi|^2,  omega^2 = gamma k^2 / (rho j)
a0, w = sp.symbols("a omega", positive=True)
th = k * z - w * t
ph = sp.Matrix([a0 * sp.cos(th), a0 * sp.sin(th), 0])
pi_ = rho * j * sp.diff(ph, t)                       # kanonikus impulzus
g_w = rho * j * w**2 / k**2                          # gamma a diszperzióból
u = sp.simplify(pi_.dot(pi_) / (2 * rho * j) + g_w * curl(ph).dot(curl(ph)) / 2)
S = sp.simplify(ph.cross(pi_))                       # spinsűrűség (Noether)
print("\n4. energiasűrűség =", u, "| spinsűrűség =", list(S))
print("   energia/|perdület| =", sp.simplify(u / sp.Abs(S[2])),
      "=> ha ennek a hullámnak a perdülete ħ-sal változik, az energiája ħ omegával (az A13-ból ez nem következik)")

lin = sp.Matrix([a0 * sp.cos(th), 0, 0])              # lineárisan poláros hullám
plin = rho * j * sp.diff(lin, t)
ulin = sp.simplify(plin.dot(plin) / (2 * rho * j) + g_w * curl(lin).dot(curl(lin)) / 2)
print("   lineárisan poláros hullám: energiasűrűség =", ulin, "| spinsűrűség =", list(lin.cross(plin)),
      "=> a nettó perdület nem rögzíti az energiát")
# kappa = 0 mellett phi -> phi + grad(chi): a rugalmas tag változatlan, a mozgási csak statikus chi-re
for nm, ch in (("statikus", sp.Function("chi")(x, y, z)), ("időfüggő", sp.Function("chi")(t, x, y, z))):
    gr = sp.Matrix([sp.diff(ch, q) for q in X])
    print(f"   {nm} chi: rot grad(chi) =", list(sp.simplify(curl(gr))), "| d/dt grad(chi) nulla?",
          all(sp.diff(q, t) == 0 for q in gr))

# 5. A nyírási hullám torzulása: van-e spin-2 (+, x) része?
f1, f2 = sp.Function("f"), sp.Function("g")
cs = sp.Symbol("c", positive=True)
uu = sp.Matrix([f1(z - cs * t), f2(z - cs * t), 0])
eps = sp.Matrix(3, 3, lambda m, n: (sp.diff(uu[m], X[n]) + sp.diff(uu[n], X[m])) / 2)
print("\n5. Nyírási hullám z irányban: eps_xx - eps_yy =", eps[0, 0] - eps[1, 1],
      "| eps_xy =", eps[0, 1], "| eps_xz nulla?", eps[0, 2] == 0)
print("   => a + és x (spin-2) rész nulla, a hullám spin-1 jellegű")

# 6. A saját gravitáció skálája (nem a hullámtermészet határa)
G, hbar = 6.674e-11, 1.054571817e-34
mP = (hbar * c / G) ** 0.5
print(f"\n6. Planck-tömeg: {mP:.3e} kg")
for name, m in [("elektron", 9.109e-31), ("proton", 1.6726e-27),
                ("nagy molekula (25 000 u)", 25000 * 1.6605e-27), ("Planck-tömeg", mP)]:
    print(f"   {name}: 2(m/m_P)^2 = {2*(m/mP)**2:.2e}")

# Vákuumenergia
rho_vac_planck = hbar * c / 1.616e-35**4
rho_de = 0.69 * 3 * (67.7e3 / 3.0857e22) ** 2 * c**2 / (8 * 3.14159265 * G)
print(f"\nVákuumenergia Planck-levágással: {rho_vac_planck:.1e} J/m^3, "
      f"mért sötét energia: {rho_de:.1e} J/m^3, arány: {rho_vac_planck/rho_de:.0e}")
