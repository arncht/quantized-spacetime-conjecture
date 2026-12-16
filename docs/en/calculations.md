# QSC – detailed calculations

[Magyar változat](../szamitasok.md)

This file contains the calculations behind the statements in the [README](../../README.md) and the [details](details.md). The Mercury orbit, the light deflection, the accelerations, the supernova fits, the black-hole times and the numbers in sections 9–11 can be reproduced with the programs in [`scripts/`](../../scripts/); the other values are hand calculations or estimates.

## 1. Gravity

### 1.1 The metric

Three **assumed** properties of the quanta around a mass: a radial size reduced by √u, an unchanged tangential size, and an excitation-transfer rate (clock) slowed by the same √u. This gives

$$ds^2=-u\,c^2dt^2+\frac{dr^2}{u}+r^2d\Omega^2,\qquad \frac{\ell}{\ell_\infty}=\frac{\nu}{\nu_\infty}=\sqrt u,\qquad u=1-\frac{2GM}{c^2r}$$

which is the Schwarzschild metric. Here r is the areal radius (a sphere of radius r has area 4πr²) and t is the clock of a distant observer. The dr²/u term means that dr corresponds to a local length dr/√u, so if a quantum is the local ruler, its radial size is proportional to √u. This previously read ℓ/ℓ∞ = u; that does not give this metric, and the locally measured speed of light would not stay c.

The form of u(r) and the √u rule for clock and size are input assumptions: none has been derived from the equations of motion of the medium. The agreements below therefore show that the assumptions give the same predictions as general relativity, not that the medium must behave this way.

**Which acceleration?** "g" can stand for several different quantities:

| Quantity | Measured with | Value |
| --- | --- | --- |
| Coordinate acceleration, \|d²r/dt²\|, of a body released from rest | r and the distant clock (t) | u·GM/r² |
| Radial fall, \|d²r/dτ²\| | r and the falling body's own clock (τ) | GM/r² (exact) |
| Local proper acceleration of an observer at rest | local accelerometer | GM/(r²√u) |
| Redshift-weighted acceleration: √u times the local one | value converted to far away | (c²/2)·du/dr = GM/r² (exact) |

The local value also follows from the gradient taken with a local ruler: −c²·√u·d(ln √u)/dr. In a weak field all four are the same, Newton's GM/r². At the surface of the Sun the coordinate acceleration is 4·10⁻⁶ smaller and the local one 2·10⁻⁶ larger than that, but at 3r_s the factors are already 0.67 and 1.22.

### 1.2 Relation between clock and size

Variants computed with 40-digit orbit integration (`scripts/gravitacio.py`). The attraction column is the redshift-weighted acceleration in a weak field:

| Clock rate | Radial size | Attraction (g / g_Newton) | Mercury perihelion (″/century) | Light deflection at the Sun's limb (″) |
| --- | --- | --- | --- | --- |
| √u | √u | 1.000 | 42.98 | 1.751 |
| u | unchanged | 2.000 | 42.98 (*) | 1.751 |
| u | √u | 2.000 | 57.31 (*) | 2.627 |
| constant | √u | 0 | no bound orbit | 0.876 |
| √u, but u = exp(−r_s/r) | √u | 1.000 | 28.65 | 1.751 |
| Measured | | 1 | 42.98 ± 0.04 | 1.75 |

(*) Using Mercury's measured orbit shape and number of revolutions. These variants are excluded by the doubled attraction: the orbital period would be √2 times shorter than measured.

Pure spatial compression does not make objects fall and gives only half the light deflection. Falling is caused by the slowing of the rate. Agreement on Mercury and light deflection is not enough by itself: the second row reproduces both and is still wrong.

### 1.3 Where does the 1/r come from?

| Mechanism | Compression vs distance | Result |
| --- | --- | --- |
| Elastic displacement | displacement ∝ 1/r², zero volume change outside the body, shear ∝ 1/r³ | ruled out; two such bodies do not even attract each other (Eshelby) |
| Steady energy exchange proportional to mass, by diffusion | ∝ M/r | works to first order, not to second (see below) |
| Postulated field equation | ∝ M/r | works, but does not explain |

For steady-state diffusion:

$$\nabla^2\delta T=-\frac{q}{\kappa}\;\Rightarrow\;\delta T(r)=\frac{Q}{4\pi\kappa r},\qquad \sqrt u=\frac{\ell}{\ell_\infty}=\frac{T_\infty}{T}\;\Rightarrow\;1-u\approx\frac{2GM}{c^2r}$$

The source strength Q must be proportional to mass, not luminosity.

This gives the desired form only to first order. The simplest, linear diffusion yields √u = 1/(1 + GM/(c²r)), that is u ≈ 1 − 2GM/(c²r) + 3(GM/(c²r))². Because of the second-order term (with clock and radial size still √u) Mercury's perihelion advance would be only 21.49″/century instead of the measured 42.98″. The diffusion picture therefore **does not work** in this form; a nonlinear equation would be needed.

## 2. Light

In the isotropic description both the quantum size and the rate decrease by (1 − U), with U = GM/(c²r). The speed of light seen from afar is their product:

$$\frac{c_{\text{far}}}{c}=\frac{\ell}{\ell_\infty}\cdot\frac{\nu}{\nu_\infty}\approx1-2U$$

In the Schwarzschild description the radial speed is c·(1 − r_s/r) and the tangential speed c·√(1 − r_s/r):

| Location | Radial | Tangential |
| --- | --- | --- |
| Surface of the Sun | 0.9999958 c | 0.9999979 c |
| Surface of a neutron star | ~0.66 c | ~0.81 c |
| Photon sphere (1.5 r_s) | 0.33 c | 0.58 c |

**Propagation law of granular space: open.** QSC has no derived rule for how one quantum passes a wave on to the next. If graininess slows shorter waves quadratically, the general form is:

$$v_g\approx c\left(1-\eta\,(k\ell)^2\right),\qquad \eta\ \text{unknown}$$

The continuous energy function of 9.1 gives no dispersion for κ = 0. This does not prove the same for the granular structure, however, because the size of the quanta does not appear in the continuous description.

As an illustration: on the simplest cubic lattice, where each point is coupled only to its nearest neighbours, η = 1/8 along a lattice axis and η = 1/24 along the body diagonal. The 1/8 was previously used here as the basis of calculation. This value and the delay of light derived from it are **no longer claims of QSC**, because they do not follow from the medium.

**What do gamma-ray bursts constrain?** (`scripts/kvantummeret.py`) The analyses describe quadratic dispersion, with light slower at high energy, by v/c = 1 − (3/2)(E/E_QG,2)² with constant E_QG,2. In QSC the quanta grow while the light travels, ℓ = ℓ₀/(1+z), so kℓ is constant. Comparing the two forms bounds only the **combination** of η and the size:

$$\eta\,\ell_0^2<\frac32\left(\frac{\hbar c}{E_{\text{QG},2}}\right)^2F(z),\qquad F(z)=\frac{\int_0^z(1+z')^2\,dz'/H(z')}{\int_0^z dz'/H(z')}$$

| Analysis (95% level) | E_QG,2 (GeV) | Upper bound on η·ℓ₀² | Allowed η if ℓ₀ ≥ 1.1·10⁻²³ m (5.3) |
| --- | --- | --- | --- |
| GRB 090510, Fermi 2013 (as quoted by LHAASO) | 1.3·10¹¹ | 7.1·10⁻⁵⁴ m² | ≲ 6·10⁻⁸ |
| GRB 221009A, [LHAASO 2024](https://arxiv.org/abs/2402.06009) | 6.9·10¹¹ | 1.4·10⁻⁵⁵ m² | ≲ 10⁻⁹ |
| GRB 221009A, [Hua et al. 2026](https://doi.org/10.3390/universe12010003) | 1.37·10¹² | 3.6·10⁻⁵⁶ m² | ≲ 3·10⁻¹⁰ |

On their own these measurements **do not bound the quantum size**; they do so only if η is known. The last two rows analyse the same burst: they are separate analyses, not independent observations. Each assumes that it handles delays between the emission of light of different energies correctly; Hua et al. note that delays intrinsic to the source could relax the bound.

The [2025 analysis by Xi and Shu](https://arxiv.org/abs/2508.00656), also of GRB 221009A, is not in the table. Its conversion is not consistent: its equations (3) and (5) give about 1.1·10¹² GeV for the strictest case, not the published 10¹³ GeV.

## 3. Gravitational waves and rotation

In an elastic medium, the ratio of compression-wave to shear-wave speed is

$$\frac{c_L}{c_T}=\sqrt{\frac{2(1-\nu)}{1-2\nu}}$$

| Poisson ratio | c_L / c_T |
| --- | --- |
| 0 | 1.41 |
| 0.25 | 1.73 |
| 0.40 | 2.45 |
| 0.49 | 7.1 |
| 0.499 | 22.4 |

Since the shear wave travels at c (GW170817), a compression wave would be faster than light. No such polarization is observed, so Vacuum II is **assumed** to be dynamically incompressible (ν → 1/2).

This limit does not solve the problem by itself. As ν → 1/2, c_L → ∞: the compression wave turns into a constraint (∇·**u** = 0) and pressure propagates instantaneously. This has to be reconciled with relativity, and also with the fact that in QSC gravity itself is compression. That requires the full dynamics of the medium, which is still missing.

The twist caused by a rotating body falls off as 1/r³, the distance dependence of Lense–Thirring precession. Gravity Probe B (polar orbit, averaged):

| Effect | GR prediction | Measured |
| --- | --- | --- |
| Frame dragging | 39.2 mas/yr | 37.2 ± 7.2 |
| Geodetic precession | 6606 mas/yr | 6602 ± 18 |

## 4. Thermodynamics

For a radiation-like quantum (U = aT⁴V, P = U/3V):

$$dU=-P\,dV\;\Rightarrow\;T\,V^{1/3}=\text{const}\;\Rightarrow\;T\propto\frac{1}{\ell}$$

If the heat of the quanta gravitates, it would act as extra radiation in the early universe. From N_eff = 2.99 ± 0.17 (ΔN_eff < 0.3), the thermal energy of the quanta can be at most about 7% of that of the photons.

**Where does the energy of light go in redshift?** The energy of a photon is E = hc/λ, and λ stretches together with the quanta (λ ∝ ℓ), so E ∝ 1/ℓ. In standard cosmology the question of the lost energy is delicate, because there is no global energy conservation in expanding spacetime. QSC proposes the following answer: the photon gas exerts pressure on the quanta (P = U/3V) and does work on them as they grow:

$$dU_{\text{light}}=-P\,dV\;\Rightarrow\;U_{\text{light}}\propto V^{-1/3}\propto\frac{1}{\ell}$$

This is exactly the measured redshift and the T ∝ 1/ℓ cooling of the background radiation. The same law also gives the rule ℓ ∝ 1/T (A6).

**The other half of the accounting is missing.** The equation above only shows how much energy the light gives up. For the energy not to be lost, the medium has to take up the same amount:

$$dU_{\text{medium}}=+P_{\text{light}}\,dV$$

Which energy term grows by this amount is not specified. It cannot be the quanta's own heat, because by A6 that also decreases during growth and needs a recipient of its own. The elastic or kinetic energy of the medium is a candidate, but this requires an equation of motion for the expansion. Until then "not lost" is an assumption, not a result.

## 5. Cosmology

### 5.1 Supernova fits

Pantheon+ (1580 supernovae, z > 0.01, full STAT+SYS covariance, absolute magnitude marginalized analytically):

| Model | Parameter | Δχ² vs ΛCDM |
| --- | --- | --- |
| ΛCDM | Ωm = 0.333 | 0 |
| Walls and voids (Timescape) | void fraction 0.85 | 5.1 |
| Power law, ℓ ∝ t^p | p = 1.402 | 8.5 |
| Energy of quantum boundaries + matter (D = 2) | Ωm = 0.15 | 2.4 |
| Same, Ωm = 0.31 fixed | — | 43.5 |
| Uniform growth, ℓ ∝ t | — | 104 |
| Matter only | — | 693 |

The power-law version conflicts with the early universe (light elements would form over 16 thousand years instead of 3 minutes). In the walls-and-voids version the effect of voids is expected to be negligible in the early universe, but no separate calculation has checked this yet.

For every model the outer (1 + z) factor of the distance uses the redshift measured from the Solar System (z_HEL), and the cosmological distance uses the redshift relative to the background radiation (z_HD). The Timescape row previously used z_HD for both, which gave the old value of 6.3.

The walls-and-voids row is a fit of the Timescape model (Wiltshire), not of an expansion law derived from QSC. It supports QSC only if the Timescape dynamics can be derived from the behaviour of the quanta, which is open.

### 5.2 Age of the universe (walls-and-voids picture)

| Parameters | Age measured in walls | Space average |
| --- | --- | --- |
| Void fraction 0.70, H₀ = 61.7 | 14.2 billion years | 17.6 billion years |
| Void fraction 0.85, H₀ = 67.7 | 14.1 billion years | 18.6 billion years |
| Void fraction 0.85, H₀ = 73 | 13.0 billion years | 17.3 billion years |

The Timescape formulas (Wiltshire, 2009) were written down from memory; the z = 0 limit was checked.

### 5.3 Quantum size in the past: the lower bound

If ℓ ∝ 1/T and a quantum cannot be smaller than ℓ_min, then for quanta to exist already at temperature T,

$$\ell_0\ge\ell_{\min}\,\frac{T}{T_0},\qquad T_0=2.7\ \text{K}$$

With ℓ_min equal to the Planck length, and compared with the LHAASO bound of section 2:

| When did quanta have to exist? | Temperature | ℓ₀ at least | Allowed η |
| --- | --- | --- | --- |
| Release of the background radiation | ~3000 K | 2·10⁻³² m | practically any |
| Formation of light elements | ~10⁹ K | 6·10⁻²⁷ m | ≲ 4·10⁻³ |
| Formation of protons | ~1.8·10¹² K (~20 µs) | **1.1·10⁻²³ m** | ≲ 10⁻⁹ |

**The last row is the decisive one**, because by A10 matter is a knot of the quantum medium: protons cannot have existed before the quanta. The bound rests on three assumptions: ℓ ∝ 1/T also in the early universe (A6), a minimum size of one Planck length, and matter made of quanta (A10).

**Decision on the conflicting size limits.** The η = 1/8 lattice model would allow quanta of at most 1.1·10⁻²⁷ m, ten thousand times smaller than the lower bound above. The lattice model was an illustrative example and did not come from the QSC medium, so it is the one that was dropped. A6, A10 and the minimum size of one Planck length remain.

This has a price: granular space has to be almost perfectly free of dispersion (η ≲ 10⁻⁹ if the delay is quadratic). QSC does not yet explain **why** it would be. A symmetry might cancel the quadratic term, but this has to be derived from the interaction between the quanta. If that fails, one of the three assumptions above has to change.

**Rough upper estimate.** If waves much shorter than a quantum cannot propagate (section 7), the shortest-wavelength light ever detected also sets a limit. The [1.4 PeV photon](https://www.nature.com/articles/s41586-021-03498-z) seen by LHAASO has a wavelength of 8.9·10⁻²² m, so

$$10^{-23}\ \text{m}\lesssim\ell_0\lesssim10^{-21}\ \text{m}$$

The upper limit is only an order of magnitude, because the exact factor depends on the unknown propagation law. This is not a measured size but the range in which the current assumptions can hold together.

### 5.4 Size and number of quanta

| Quantum size today | Quanta along the radius of the observable universe | Total |
| --- | --- | --- |
| 1.1·10⁻²³ m (lower bound, 5.3) | at most ~4·10⁴⁹ | at most ~3·10¹⁴⁹ |
| 1.6·10⁻³⁵ m (Planck length, for comparison only) | ~3·10⁶¹ | ~9·10¹⁸⁴ |

## 6. Black holes

All values are for non-rotating bodies (`scripts/fekete_lyuk.py`). Three things have to be kept apart.

**(a) Tortoise coordinate.** For radial light c dt = dr/u, whose integral is

$$r_*(r)=r+r_s\ln\left(\frac{r}{r_s}-1\right),\qquad r_*\;\xrightarrow{\;r\to r_s\;}\;-\infty$$

This is a coordinate with the dimension of length, not a time.

**(b) Escape time.** By the distant clock, light starting from r reaches R in

$$\Delta t=\frac{r_*(R)-r_*(r)}{c}=\frac1c\left[R-r+r_s\ln\frac{R-r_s}{r-r_s}\right]\;\xrightarrow{\;r\to r_s\;}\;+\infty$$

The infinite time on the distant clock does not prove that nothing crosses the horizon. For a body dropped from infinity, the fall from r to r_s takes a finite time by its own clock:

$$\tau=\frac{2r_s}{3c}\left[\left(\frac{r}{r_s}\right)^{3/2}-1\right]$$

For example 0.28 ms from 3r_s at 10 solar masses.

**(c) Horizonless surface.** This is a separate assumption of QSC: because the quanta have a minimum size, the Schwarzschild metric ends at a surface r₀ > r_s where u = u_min > 0, and this surface reflects part of the wave. The formation, stability and reflectivity of such an object have not been worked out. The echo estimates rest on this assumption.

Fading of a collapsing body (this is still the result for Schwarzschild with a horizon):

| Object | Redshift e-folding (2r_s/c) | Brightness e-folding (3√3·GM/c³) |
| --- | --- | --- |
| 10 solar masses | 0.20 ms | 0.26 ms |
| 62 solar masses | 1.2 ms | 1.6 ms |
| Sgr A* | 85 s | 110 s |
| M87* | 1.5 days | 1.9 days |

**Echoes.** The delay is the round-trip time between the photon sphere (1.5 r_s) and the surface:

$$\Delta t=\frac{2}{c}\left[r_*(1.5\,r_s)-r_*(r_0)\right]\approx2\,\frac{r_s}{c}\left(|\ln u_{\min}|-0.19\right)$$

The constant is 1.5 + ln 0.5 − 1 = −0.193. Since the size ratio is √u:

$$u_{\min}=\left(\frac{\ell_{\min}}{\ell_\infty}\right)^2$$

If ℓ_min is the Planck length and ℓ∞ is today's lower bound, 1.1·10⁻²³ m (5.3), then u_min = 2.3·10⁻²⁴. A larger ℓ∞ gives a smaller u_min and a longer delay, so the "QSC" column is a **lower bound**. The dependence is weak (logarithmic): even near the rough upper limit of 5.3 the delay is only about 12–17% longer.

| Object | u_min = 10⁻¹⁰ | QSC: u_min = 2.3·10⁻²⁴ | u_min = 10⁻⁴⁰ | u_min = (ℓ_P/r_s)² |
| --- | --- | --- | --- | --- |
| 10 solar masses | 0.0045 s | 0.011 s | 0.018 s | 0.036 s |
| 62 solar masses | 0.028 s | 0.066 s | 0.11 s | 0.23 s |
| 142 solar masses | 0.064 s | 0.15 s | 0.26 s | 0.52 s |
| Sgr A* | 32 min | 77 min | 2.2 h | 4.9 h |
| M87* | 34 days | 80 days | 136 days | 328 days |

The last column is the usual assumption in the literature: the surface lies at a proper distance of roughly a Planck length (here 2ℓ_P) from the horizon. The previously quoted 0.04–0.5 s came from this, not from the minimum size of the quanta. QSC's own assumptions give at least about 0.011–0.15 s for 10–142 solar masses. The numbers change for rotating bodies.

## 7. Far future

**The propagation limit (conditional).** This section assumes that waves much shorter than a quantum cannot propagate. The exact limit depends on the open propagation law (section 2). As an illustration it uses the simplest lattice, where ω = (2c/ℓ)·sin(kℓ/2), so the highest frequency is reached at k = π/ℓ:

$$f_{\max}=\frac{c}{\pi\ell}$$

The free-space wavelength of light of this frequency is λ₀ = c/f = πℓ, whereas measured on the lattice it is λ = 2ℓ. A material source emits light of a **given frequency**, so the condition used in the table is λ₀ > πℓ. Another propagation law would change the factor π, which shifts the times but not their order.

The limit applies to **newly emitted** light. Light already under way stretches together with the quanta, so its wavelength always spans the same number of quanta and never reaches the limit.

QSC has no expansion law of its own, so the two columns are two known limiting cases, not QSC predictions. Exponential expansion is the future of the standard model with dark energy. Latest times (today's ℓ = 1.1·10⁻²³ m, `scripts/kvantummeret.py`; gamma 10⁻¹² m, X-ray 10⁻¹⁰ m, visible 5·10⁻⁷ m):

| Event | Exponential expansion | Matter-only, decelerating expansion |
| --- | --- | --- |
| Quanta reach proton size | ~330 billion years | ~10²² years |
| Gamma rays fall silent | ~430 billion years | ~7·10²⁵ years |
| X-rays fall silent | ~510 billion years | ~7·10²⁸ years |
| Visible light falls silent | ~660 billion years | ~3·10³⁴ years |
| Radio (1 m) falls silent | ~910 billion years | ~7·10⁴³ years |

With larger quanta today everything comes earlier: near the rough upper limit of 5.3 (3·10⁻²² m), under exponential expansion, they would reach proton size after about 270 billion years and the limit for visible light after about 600 billion.

**Black-hole evaporation (conditional estimate).** The following uses the usual temperature and rate of Hawking radiation, which were derived for a black hole with a horizon. For the horizonless object of QSC (section 6) it has not been worked out whether it radiates, at what temperature, or how fast. The table therefore only shows what would happen **if** the object radiated like an ordinary black hole.

The condition for evaporation is then:

$$T_{\text{quantum}}<T_{\text{black hole}}<\sim3\cdot10^{19}\times T_{\text{quantum}}$$

| Scenario (one solar-mass black hole) | Starts evaporating | Stops | Fully evaporates? |
| --- | --- | --- | --- |
| Exponential, ℓ = 1.1·10⁻²³ m | ~320 billion years | at the latest ~780 billion years later | no |
| Matter only, ℓ = 1.1·10⁻²³ m | ~4·10²¹ years | at the latest ~7·10⁵⁰ years | no |
| Matter only, Planck-size quanta | ~4·10²¹ years | ~4·10⁶⁸ years | yes |

Complete evaporation would take about 2·10⁶⁷ years, so it finishes only in the last case. Planck-size quanta today, however, are not compatible with the lower bound of 5.3, so under QSC's current assumptions evaporation would stop before the end.

## 8. Dark matter

**(A) Uncharged knots.** The amount of ordinary (baryonic) matter is fixed at about 5% independently by the light-element abundances and the background radiation; dark matter is about 27% (ratio ≈ 5.4). Dark matter therefore cannot be free protons, electrons or quarks; quarks combined into protons and neutrons after about 10 μs. Uncharged, sufficiently heavy knots existed before the background radiation, carry no twist and therefore do not interact with light, and are stable.

**(B) Quantum-size effect.** The acceleration threshold seen in galaxy rotation curves:

$$a_0\approx1.2\cdot10^{-10}\ \text{m/s}^2,\qquad \frac{cH_0}{2\pi}=\frac{3\cdot10^{8}\cdot2.27\cdot10^{-18}}{2\pi}\approx1.1\cdot10^{-10}\ \text{m/s}^2\quad(H_0=70\ \text{km/s/Mpc})$$

**Why dark matter cannot be the mass of the quanta themselves.** If every quantum had a constant rest energy, it would dilute cosmically like matter (∝ 1/V). The measured dark-matter density (about 2.2·10⁻²⁷ kg/m³) would require about 3·10⁻⁹⁶ kg per 1.1·10⁻²³ m quantum. Around galaxies, however, dark matter is about a hundred thousand times denser than average, while the density of the quanta grows by only about 10⁻⁶ due to compression. This cannot form halos.

**Excluded candidate: black holes of stellar origin.** Microlensing rules them out over most mass ranges; as far as I know only the asteroid-mass window (about 10¹⁴–10¹⁹ kg) for primordial black holes remains open.

## 9. Light and electromagnetism

According to the conjecture, light and gravitational waves are two vibration modes of the same medium: a gravitational wave is a wave of **shear** of the quanta, light is a wave of their **own rotation**. For light this works in vacuum; for gravitational waves, in its present form, it does not (9.2). The calculations can be checked with [`scripts/elektromagnesesseg.py`](../../scripts/elektromagnesesseg.py).

### 9.1 The medium

The medium is described by two three-component fields: displacement (**u**) and the quanta's own rotation (**φ**), six degrees of freedom per point in total. This is a micropolar (Cosserat) elastic medium. In the isotropic case the energy density is:

$$W=\mu\,\varepsilon_{ij}\varepsilon_{ij}+\frac{\lambda}{2}(\operatorname{tr}\varepsilon)^2+\kappa\left|\tfrac12\nabla\times\mathbf u-\boldsymbol\varphi\right|^2+\frac{\gamma}{2}\left|\nabla\times\boldsymbol\varphi\right|^2$$

The kinetic energy is ½ρ·u̇² + ½ρj·φ̇², where j is the rotational inertia of a quantum (roughly ℓ²/10). The κ term measures how far a quantum is rotated relative to the collective rotation of its surroundings.

### 9.2 Two transverse waves

From the energy function of 9.1 (L = kinetic energy − W) the equations of motion are:

$$\rho\ddot{\mathbf u}=\mu\nabla^2\mathbf u+(\lambda+\mu)\nabla(\nabla\cdot\mathbf u)-\kappa\,\nabla\times\left(\tfrac12\nabla\times\mathbf u-\boldsymbol\varphi\right)$$

$$\rho j\ddot{\boldsymbol\varphi}=2\kappa\left(\tfrac12\nabla\times\mathbf u-\boldsymbol\varphi\right)-\gamma\,\nabla\times(\nabla\times\boldsymbol\varphi)$$

This gives the dispersion relation of transverse waves:

$$\left[\left(\mu+\tfrac{\kappa}{2}\right)k^2-\rho\omega^2\right]\left[\gamma k^2+2\kappa-\rho j\omega^2\right]-\kappa^2k^2=0$$

| Branch | k → 0 | For κ = 0 | Polarization | Corresponds to |
| --- | --- | --- | --- | --- |
| Shear | ω² ≈ μk²/ρ | ω = k√(μ/ρ) | two vector modes, 90° apart (spin 1) | the gravitational wave according to the conjecture, but the spin does not match |
| Rotation | ω² → 2κ/(ρj) | ω = k√(γ/(ρj)) | two vector modes, 90° apart (spin 1) | light |

This previously had μ + κ instead of μ + κ/2; the energy function above gives the latter. For long waves the shear speed is therefore √(μ/ρ) regardless of κ: the rotation of the quanta then follows their surroundings and the κ term adds no stiffness. Results based on κ = 0 (9.3–9.6) are not affected by the correction.

Of the six degrees of freedom, the two branches account for 2 + 2 modes. The remaining two are longitudinal:

| Mode | Dispersion | For κ = 0 |
| --- | --- | --- |
| Longitudinal **u** | ω² = (λ + 2μ)k²/ρ | unchanged; its absence needs a separate justification (section 3) |
| Longitudinal **φ** | ω² = 2κ/(ρj), does not propagate | ω = 0: no restoring force; related to the Gauss constraint of 9.4 |

**The shear branch is not spin 2.** A shear wave travelling along z has the displacement **u** = (f(z−ct), g(z−ct), 0). Its strain is

$$\varepsilon_{xz}=\tfrac12f',\quad\varepsilon_{yz}=\tfrac12g',\qquad\varepsilon_{xx}=\varepsilon_{yy}=\varepsilon_{xy}=0$$

The + and × polarizations of a gravitational wave would need strain in the plane perpendicular to propagation (ε_xx = −ε_yy and ε_xy), but these are zero here. Under a rotation by θ about the propagation direction the two shear modes rotate by θ, not 2θ, so they are spin 1 in character. The GW170814 polarization measurement favours tensor modes over purely vector ones, so the model in this form **conflicts with measurements**.

A possible way out: the quanta's own shape (A2) as an independent, symmetric, traceless tensor field. Its equation of motion, its coupling to matter, and the requirement that only the two tensor modes propagate have yet to be worked out.

### 9.3 A11: the quanta can rotate freely

If κ ≠ 0, the rotational branch has a frequency gap at k = 0, so the photon would have a mass: m_γc² = ħ√(2κ/(ρj)). The measured bound m_γ < 10⁻¹⁸ eV gives:

$$\frac{\kappa}{\rho j}<1.2\cdot10^{-6}\ \text{s}^{-2}$$

Compared with the quantum's own rotational scale (c²/ℓ²) this is at most 1.5·10⁻⁶⁹ (ℓ = 1.1·10⁻²³ m) or 3·10⁻⁹³ (Planck length). The measurement thus gives only an upper bound. QSC assumes something stronger (A11): the coupling is exactly zero, which a symmetry has to guarantee: the energy of a quantum cannot depend on its rotation, only on how it twists in a vortex-like way relative to its neighbours. Here κ is an elastic stiffness, not friction: it stores energy rather than dissipating it. κ = 0 therefore means that nothing restores a rotated quantum to its original position.

**This is not yet the full gauge symmetry of electromagnetism.** For κ = 0 the shift φ → φ + ∇χ leaves the Lagrangian unchanged only if χ is constant in time; for time-dependent χ the kinetic term changes through φ̇ → φ̇ + ∇χ̇. The full symmetry also needs a scalar potential Φ:

$$\mathbf E\propto-\dot{\boldsymbol\varphi}-\nabla\Phi,\qquad \boldsymbol\varphi\to\boldsymbol\varphi+\nabla\chi,\quad\Phi\to\Phi-\dot\chi$$

Varying Φ then also gives the Gauss constraint ∇·**E** = 0, which in 9.4 is currently a separate initial condition. What Φ is in the picture of the quanta is open.

The same condition also rules out that the mere mechanical rotation of a body creates a magnetic field through the κ coupling. A rotating body creates a collective rotation of the quanta (½∇×**u**, frame dragging), and with κ = 0 this does not turn the quanta's own rotation (**φ**). This concerns only this one mechanism: electric currents can flow even in a body that is neutral overall, and they create a magnetic field, as inside the Earth or the Sun.

### 9.4 Maxwell's equations

With κ = 0 the Lagrangian of the rotational part is:

$$L=\tfrac12\rho j\,\dot{\boldsymbol\varphi}^2-\tfrac12\gamma\,(\nabla\times\boldsymbol\varphi)^2$$

This is the source-free electromagnetic Lagrangian ½(ε₀E² − B²/μ₀) (in the gauge φ⁰ = 0) if

$$\mathbf E\propto-\dot{\boldsymbol\varphi},\qquad \mathbf B\propto\nabla\times\boldsymbol\varphi$$

Then ∇·**B** = 0 and ∇×**E** = −∂**B**/∂t hold identically, and the equation of motion is ∇×**B** = (1/c²)∂**E**/∂t. The fourth equation, Gauss's law, does not follow completely: the equation of motion only implies that ∇·**E** is constant in time. In vacuum ∇·**E** = 0 is therefore an initial condition. In QSC the sources are the knots (A10), but the coupling between the knots and the φ field and the motion of charged matter have not been worked out. The vacuum part is MacCullagh's 1839 result on a "rotationally elastic ether", applied to the space quanta.

Pictured: around a charge the quanta rotate steadily (electric field), and the magnetic field is where this rotation forms a vortex.

### 9.5 A12: equal speeds

$$c_{\text{GW}}^2=\frac{\mu}{\rho},\qquad c_{\text{light}}^2=\frac{\gamma}{\rho j}$$

According to GW170817 the two are equal to within 10⁻¹⁵. In the energy function of 9.1, μ, ρ, γ and j are independent constants, so the equality does not follow from it. It holds if we assume (A12) that **the inertia of the medium comes from its own elastic energy**: ρ = μ/c² and ρj = γ/c². These two relations have not been derived. If they are true, then:

- both speeds are exactly c,
- ℓ drops out, so the growth of the quanta does not change the speed of light.

**Equal speeds do not imply equal bending or equal Shapiro delay.** That requires both waves to travel in the same metric (1.1), that is, to couple to the compression of the quanta in the same way. The energy function of 9.1 is quadratic, so for κ = 0 the waves in it do not interact with the compression at all: not even light deflection follows from it. The common metric is currently a separate assumption. Deriving it needs the higher-order terms that specify how μ, ρ, γ and j depend on compression.

### 9.6 A13 and E = hf: a conditional link

Discrete space alone does not give energy in portions: on a classical lattice the amplitude of vibrations is continuous. A13 assumes that the angular momentum of a space quantum can only change in units of ħ. This section records how far QSC gets from there, and where a step is missing.

**(a) Derived result.** For a circularly polarized classical wave, **φ** = a(cos(kz−ωt), sin(kz−ωt), 0), the Lagrangian of 9.4 gives an energy density of ρjω²a² and a spin density of |**φ** × ρj**φ̇**| = ρjωa², so

$$\frac{\text{energy}}{\text{angular momentum}}=\omega$$

**(b) Conditional consequence.** If the total angular momentum of **this wave** changes by ħ, its energy changes by

$$\Delta E=\hbar\omega=hf$$

This agrees with the Planck–Einstein relation.

**(c) Missing step.** The condition in (b) does not follow from A13, so **the general E = hf has not been derived**:

- A13 is about the own angular momentum of a single space quantum. In the wave, the angular momentum **density** of the quanta's own rotation is ρj**φ̇**, and the angular momentum of a quantum of volume V_q is its integral, ∫ρj**φ̇** dV ≈ ρj**φ̇**·V_q if the wavelength is much longer than the quantum. It oscillates and averages to zero over a period. (b) is about the spin of the whole wave, which extends over many quanta. The link between the two has not been worked out.
- For a linearly polarized wave even (b) does not help: it has energy, but its total angular momentum is zero, so quantizing the net angular momentum says nothing about its energy.
- Single-photon statistics do not follow either. In single-photon experiments (Grangier–Roger–Aspect, 1986) one portion is always absorbed by only one detector; QSC does not yet have an explanation for this.

**For comparison: the rule of quantum theory.** There, the two circular rotations are quantized separately in every vibration mode; with N₊ and N₋ portions,

$$E=(N_++N_-)\,\hbar\omega,\qquad S=(N_+-N_-)\,\hbar$$

(without the zero-point energy). This gives E = hf in general, but it is **an adopted rule, not an explanation by QSC**. The research question is whether it can be derived from the behaviour of the space quanta described by A13.

### 9.7 Consequences

1. **Magnetic monopoles.** Rotation is an angle and returns to itself after 360°. If an isolated magnetic pole exists, charge must be quantized (Dirac condition: e·g = n·h). Whether the QSC medium allows one is **open**, and does not follow from periodicity alone:
   - In 9.4 **B** ∝ ∇×**φ**, whose divergence is identically zero for a smooth **φ** defined everywhere. A monopole needs a singularity, a lattice, or a field defined patch by patch.
   - The space of rotations of a rigid cell is SO(3). Since π₂(SO(3)) = 0, the orientation of the cells by itself gives no topologically protected, point-like monopole.
   - Polyakov's result concerns a lattice theory in which the periodic variable is an angle assigned to the lattice links (compact U(1)). It would have to be shown that the rotation of the quanta gives such a theory and that it has a finite-energy solution.
2. **Common graininess correction (conditional).** QSC predicts no measurable delay, because the microscopic propagation law is open (section 2). If there is one after all, the common medium makes a correction of the form v ≈ c(1 − η(kℓ)²) conceivable for both light and gravitational waves, with the same ℓ. The coefficient η may differ between the two, because different interactions carry them, so their ratio is not known either. The linear term is absent if the dynamics of the quanta is symmetric under mirror reflection and time reversal; because of the twisted knots this has to be checked separately.

## 10. Vacuum energy

According to quantum field theory, with a Planck-length cutoff the vacuum energy density is ~ħc/ℓ_P⁴ ≈ 5·10¹¹³ J/m³. The measured dark-energy density is ~5·10⁻¹⁰ J/m³, a mismatch of ~10¹²³. This is the largest known contradiction in physics.

In QSC gravity follows the *differences* in compression of the quanta (A4). Uniform vacuum energy is the same everywhere, so in this picture it causes no local attraction: there is no direction in which bodies would fall.

**This does not yet solve the vacuum-energy problem.** In general relativity uniform energy acts not through local attraction but through the expansion rate, and that is where the 10¹²³-fold mismatch appears. It would have to be shown that in QSC uniform energy does not affect the growth of the quanta either. That needs an expansion equation of its own, which does not exist. Until then "does not gravitate" is an **assumption**. A related idea exists in the mainstream: in unimodular gravity vacuum energy drops out of the equations, but that does not explain the value of the cosmological constant either.

If the assumption is true, the accelerating expansion must have another cause; QSC proposes the different clock rates of walls and voids (section 5).

## 11. When does a particle's own gravity matter?

At a distance equal to its reduced Compton wavelength (ħ/mc), a particle of mass m compresses the quanta by:

$$\delta u=\frac{2Gm}{c^2}\cdot\frac{mc}{\hbar}=2\left(\frac{m}{m_P}\right)^2,\qquad m_P=\sqrt{\frac{\hbar c}{G}}\approx2.18\cdot10^{-8}\ \text{kg}$$

| Object | 2(m/m_P)² |
| --- | --- |
| Electron | 3.5·10⁻⁴⁵ |
| Proton | 1.2·10⁻³⁸ |
| Large molecule (25,000 u) | 7·10⁻³⁰ |
| Planck mass (~22 µg) | 2 |

At small masses the particle's own compression is negligible on this scale. Around the Planck mass it becomes of order 1: for a **point-like** particle, quantum and gravitational effects can no longer be separated there. Today's physics knows this scale too.

**This is not the limit of wave nature.** This section used to say that wave-like behaviour ends above the Planck mass. That conclusion was wrong: the matter wave of a body's centre of mass has the de Broglie wavelength λ = h/p, which also depends on speed, not the Compton wavelength. For a 25,000 u molecule at 300 m/s it is about 5·10⁻¹⁴ m, for a Planck-mass body at 1 mm/s about 3·10⁻²³ m. The wave nature of large bodies is therefore hard to observe, mainly because of disturbance by the environment (decoherence), but there is no sharp boundary at the Planck mass. QSC does not yet have its own explanation of this question.

## Measured values to be verified

The following were given from memory and must be checked against sources before publication: Cassini γ, Gravity Probe B, GW170817, GW170814 polarization, Hulse–Taylor pulsar, MICROSCOPE, N_eff (Planck), Timescape formulas, Super-Kamiokande proton lifetime, ALPHA-g, a₀ (MOND acceleration), the allowed mass window for primordial black holes, the bounds on the time variation of the fine-structure constant and G, the photon mass bound (10⁻¹⁸ eV), MacCullagh (1839), Grangier–Roger–Aspect (1986), the vacuum-energy estimate, the interference of 25,000 u molecules.
