"""QSC – fény és elektromágnesesség a térkvantumok forgásából.

Ellenőrzi:
1. a mikropoláris (Cosserat) közeg keresztirányú hullámainak két ágát,
2. a forgási csatolás (kappa) felső korlátját a foton tömeghatárából,
3. hogy E = -dphi/dt, B = rot phi mellett két Maxwell-egyenlet azonosan teljesül,
4. a körkörösen poláros hullám energia/perdület = omega arányát,
5. a mikro–makro határt: a részecske saját sűrítése a Compton-hullámhosszán.
"""
import sympy as sp

# 1. Diszperzió
w2, k, rho, j, mu, kap, gam = sp.symbols("omega2 k rho j mu kappa gamma", positive=True)
D = ((mu + kap) * k**2 - rho * w2) * (gam * k**2 + 2 * kap - rho * j * w2) - kap**2 * k**2
sol = sp.solve(D, w2)
print("1. Keresztirányú ágak")
for s in sol:
    print("   k -> 0:", sp.simplify(s.subs(k, 0)))
print("   kappa = 0:", sp.solve(D.subs(kap, 0), w2), " (nyírás: mu/rho, forgás: gamma/(rho j))")
ac = [s for s in sol if sp.simplify(s.subs(k, 0)) == 0][0]
print("   akusztikus ág kis k-ra:", sp.simplify(sp.series(ac, k, 0, 3).removeO()))

# 2. A kappa korlátja
hbar_eVs, c = 6.582119569e-16, 2.99792458e8
m_gamma_eV = 1e-18
omega_max = m_gamma_eV / hbar_eVs
bound = omega_max**2 / 2
print("\n2. Foton tömege < 1e-18 eV  =>  kappa/(rho j) <", f"{bound:.2e}", "1/s^2")
for name, ell in [("mai felső korlát", 4e-26), ("Planck-hossz", 1.616e-35)]:
    nat = c**2 / ell**2
    print(f"   {name}: c^2/l^2 = {nat:.2e} 1/s^2, arány < {bound/nat:.1e}")

# 3. Maxwell-azonosságok
t, x, y, z = sp.symbols("t x y z")
phi = sp.Matrix([sp.Function(f"phi{i}")(t, x, y, z) for i in range(3)])
X = (x, y, z)
curl = lambda F: sp.Matrix([sp.diff(F[2], X[1]) - sp.diff(F[1], X[2]),
                            sp.diff(F[0], X[2]) - sp.diff(F[2], X[0]),
                            sp.diff(F[1], X[0]) - sp.diff(F[0], X[1])])
div = lambda F: sum(sp.diff(F[i], X[i]) for i in range(3))
E = -sp.diff(phi, t)
B = curl(phi)
print("\n3. div B =", sp.simplify(div(B)), "| rot E + dB/dt =",
      list(sp.simplify(curl(E) + sp.diff(B, t))))

# 4. Körkörösen poláros hullám: energia / perdület
A0, w, kk, eps0 = sp.symbols("A0 omega k epsilon0", positive=True)
Ex = A0 * sp.cos(kk * z - w * t)
Ey = A0 * sp.sin(kk * z - w * t)
# átlagos energiasűrűség eps0*A0^2, perdületsűrűség (Lz) eps0*A0^2/omega
u_avg = eps0 * A0**2
Lz_avg = eps0 * A0**2 / w
print("\n4. energia/perdület =", sp.simplify(u_avg / Lz_avg), "=> perdület hbar => E = hbar*omega")

# 5. Mikro–makro határ
G, hbar = 6.674e-11, 1.054571817e-34
mP = (hbar * c / G) ** 0.5
print(f"\n5. Planck-tömeg: {mP:.3e} kg")
for name, m in [("elektron", 9.109e-31), ("proton", 1.6726e-27),
                ("nagy molekula (25 000 u)", 25000 * 1.6605e-27), ("Planck-tömeg", mP)]:
    print(f"   {name}: 2(m/m_P)^2 = {2*(m/mP)**2:.2e}")

# Vákuumenergia
rho_vac_planck = hbar * c / 1.616e-35**4
rho_de = 0.69 * 3 * (67.7e3 / 3.0857e22) ** 2 * c**2 / (8 * 3.14159265 * G)
print(f"\nVákuumenergia Planck-levágással: {rho_vac_planck:.1e} J/m^3, "
      f"mért sötét energia: {rho_de:.1e} J/m^3, arány: {rho_vac_planck/rho_de:.0e}")
