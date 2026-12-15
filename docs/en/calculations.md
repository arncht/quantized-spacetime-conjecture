# QSC – detailed calculations

[Magyar változat](../szamitasok.md)

This file contains the calculations behind the statements in the [README](../../README.en.md). The numerical results can be reproduced with the programs in [`scripts/`](../../scripts/).

## 1. Gravity

### 1.1 The metric

The three properties of the quanta around a mass: radial size ratio `u`, unchanged tangential size, and an excitation-transfer rate (clock) of √u. This gives

$$ds^2=-u\,c^2dt^2+\frac{dr^2}{u}+r^2d\Omega^2,\qquad u=\frac{\ell}{\ell_\infty}=1-\frac{2GM}{c^2r}$$

which is exactly the Schwarzschild metric.

### 1.2 Relation between clock and size

Variants computed with 40-digit orbit integration (`scripts/gravitacio.py`):

| Excitation-transfer rate | Newtonian attraction (g / g_Newton) | Mercury perihelion (″/century) | Light deflection at the Sun's limb (″) |
| --- | --- | --- | --- |
| ν ∝ √u | 1.000 | 42.98 | 1.751 |
| ν ∝ u | 2.000 | — | 1.751 |
| ν constant (spatial compression only) | 0 | — | 0.876 |
| Field is ln ℓ instead of ℓ/ℓ∞ | 1.000 | 28.65 | 1.751 |
| Measured | 1 | 42.98 ± 0.04 | 1.75 |

Pure spatial compression does not make objects fall and gives only half the light deflection. Falling is caused by the slowing of the rate.

### 1.3 Where does the 1/r come from?

| Mechanism | Compression vs distance | Result |
| --- | --- | --- |
| Elastic displacement | displacement ∝ 1/r², zero volume change outside the body, shear ∝ 1/r³ | ruled out; two such bodies do not even attract each other (Eshelby) |
| Steady energy exchange proportional to mass, by diffusion | ∝ M/r | works |
| Postulated field equation | ∝ M/r | works, but does not explain |

For steady-state diffusion:

$$\nabla^2\delta T=-\frac{q}{\kappa}\;\Rightarrow\;\delta T(r)=\frac{Q}{4\pi\kappa r},\qquad u\propto\frac{1}{T}\;\Rightarrow\;1-u\propto\frac{1}{r}$$

The source strength Q must be proportional to mass, not luminosity.

## 2. Light

In the isotropic description both the quantum size and the rate decrease by (1 − U), with U = GM/(c²r). The speed of light seen from afar is their product:

$$\frac{c_{\text{far}}}{c}=\frac{\ell}{\ell_\infty}\cdot\frac{\nu}{\nu_\infty}\approx1-2U$$

In the Schwarzschild description the radial speed is c·(1 − r_s/r) and the tangential speed c·√(1 − r_s/r):

| Location | Radial | Tangential |
| --- | --- | --- |
| Surface of the Sun | 0.9999958 c | 0.9999979 c |
| Surface of a neutron star | ~0.66 c | ~0.81 c |
| Photon sphere (1.5 r_s) | 0.33 c | 0.58 c |

Lattice dispersion:

$$v_g\approx c\left(1-\frac{(k\ell)^2}{8}\right)$$

From GRB 090510 (a 31 GeV photon arriving within ~0.9 s after ~2.3·10¹⁷ s of travel), my own estimate is ℓ < 4·10⁻²⁶ m.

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

Since the shear wave travels at c (GW170817), a compression wave would be faster than light. No such polarization is observed, so Vacuum II is dynamically incompressible (ν → 1/2).

Gravity Probe B (polar orbit, averaged):

| Effect | GR prediction | Measured |
| --- | --- | --- |
| Frame dragging | 39.2 mas/yr | 37.2 ± 7.2 |
| Geodetic precession | 6606 mas/yr | 6602 ± 18 |

## 4. Thermodynamics

For a radiation-like quantum (U = aT⁴V, P = U/3V):

$$dU=-P\,dV\;\Rightarrow\;T\,V^{1/3}=\text{const}\;\Rightarrow\;T\propto\frac{1}{\ell}$$

If the heat of the quanta gravitates, it would act as extra radiation in the early universe. From N_eff = 2.99 ± 0.17 (ΔN_eff < 0.3), the thermal energy of the quanta can be at most about 7% of that of the photons.

## 5. Cosmology

### 5.1 Supernova fits

Pantheon+ (1580 supernovae, z > 0.01, full STAT+SYS covariance, absolute magnitude marginalized analytically):

| Model | Parameter | Δχ² vs ΛCDM |
| --- | --- | --- |
| ΛCDM | Ωm = 0.333 | 0 |
| Walls and voids (Timescape) | void fraction 0.85 | 6.3 |
| Power law, ℓ ∝ t^p | p = 1.402 | 8.5 |
| Energy of quantum boundaries + matter (D = 2) | Ωm = 0.15 | 2.4 |
| Same, Ωm = 0.31 fixed | — | 43.5 |
| Uniform growth, ℓ ∝ t | — | 104 |
| Matter only | — | 693 |

The power-law version conflicts with the early universe (light elements would form over 16 thousand years instead of 3 minutes). The walls-and-voids version leaves the early universe untouched.

### 5.2 Age of the universe (walls-and-voids picture)

| Parameters | Age measured in walls | Space average |
| --- | --- | --- |
| Void fraction 0.70, H₀ = 61.7 | 14.2 billion years | 17.6 billion years |
| Void fraction 0.85, H₀ = 67.7 | 14.1 billion years | 18.6 billion years |
| Void fraction 0.85, H₀ = 73 | 13.0 billion years | 17.3 billion years |

The Timescape formulas (Wiltshire, 2009) were written down from memory; the z = 0 limit was checked.

### 5.3 Quantum size in the past

From ℓ ∝ 1/T and today's upper bound:

| Epoch | Temperature | Quantum size (at most) |
| --- | --- | --- |
| Today | 2.7 K | 4·10⁻²⁶ m |
| Release of the background radiation | ~3000 K | 4·10⁻²⁹ m |
| Formation of light elements | ~10⁹ K | 1·10⁻³⁴ m |

If a quantum cannot be smaller than the Planck length:

$$T_{\max}=2.7\,\text{K}\times\frac{4\cdot10^{-26}\,\text{m}}{1.6\cdot10^{-35}\,\text{m}}\approx7\cdot10^{9}\,\text{K}$$

so the quanta appeared at most ~1 second after the beginning.

### 5.4 Size and number of quanta

| Quantum size today | Quanta along the radius of the observable universe | Total |
| --- | --- | --- |
| 4·10⁻²⁶ m | ~10⁵² | ~6·10¹⁵⁶ |
| 1.6·10⁻³⁵ m | ~3·10⁶¹ | ~9·10¹⁸⁴ |

## 6. Black holes

Escape time of light from near the surface:

$$t(r)=r+r_s\ln\left(\frac{r}{r_s}-1\right)\;\xrightarrow{\;r\to r_s\;}\;\infty$$

Fading:

| Object | Redshift e-folding (2r_s/c) | Brightness e-folding (3√3·GM/c³) |
| --- | --- | --- |
| 10 solar masses | 0.20 ms | 0.26 ms |
| 62 solar masses | 1.2 ms | 1.6 ms |
| Sgr A* | 85 s | 110 s |
| M87* | 1.5 days | 1.9 days |

Echoes, if the minimum size ratio is ε:

$$\Delta t\approx2\,\frac{r_s}{c}\left(|\ln\varepsilon|-0.19\right)$$

| Object | ε = 10⁻¹⁰ | ε = 10⁻⁴⁰ | ε from the Planck length |
| --- | --- | --- | --- |
| 10 solar masses | 0.004 s | 0.018 s | 0.036 s |
| 62 solar masses | 0.028 s | 0.11 s | 0.23 s |
| 142 solar masses | 0.064 s | 0.26 s | 0.52 s |
| Sgr A* | 32 min | 2.2 h | 4.9 h |
| M87* | 34 days | 137 days | 330 days |

## 7. Far future

On a lattice only waves with λ > π·ℓ propagate. Earliest times (today's ℓ = 4·10⁻²⁶ m):

| Event | Exponential expansion | Matter-only, decelerating expansion |
| --- | --- | --- |
| Quanta reach proton size | ~410 billion years | ~4·10²⁵ years |
| Gamma rays fall silent | ~520 billion years | ~3·10²⁹ years |
| X-rays fall silent | ~600 billion years | ~10³³ years |
| Visible light falls silent | ~750 billion years | ~10³⁸ years |
| Radio (1 m) falls silent | ~1000 billion years | ~3·10⁴⁷ years |

Condition for black-hole evaporation:

$$T_{\text{quantum}}<T_{\text{black hole}}<\sim8\cdot10^{21}\times T_{\text{quantum}}$$

| Scenario (one solar-mass black hole) | Starts evaporating | Stops | Fully evaporates? |
| --- | --- | --- | --- |
| Exponential, ℓ ≤ 4·10⁻²⁶ m | ~300 billion years | ~900 billion years later | no |
| Matter only, ℓ ≤ 4·10⁻²⁶ m | ~4·10²¹ years | ~3·10⁵⁴ years | no |
| Matter only, Planck-size quanta | ~4·10²¹ years | ~4·10⁶⁸ years | yes |

## 8. Dark matter

**(A) Uncharged knots.** The amount of ordinary (baryonic) matter is fixed at about 5% independently by the light-element abundances and the background radiation; dark matter is about 27% (ratio ≈ 5.4). Dark matter therefore cannot be free protons, electrons or quarks; quarks combined into protons and neutrons after about 10 μs. Uncharged, sufficiently heavy knots existed before the background radiation, do not interact with light, and are stable.

**(B) Quantum-size effect.** The acceleration threshold seen in galaxy rotation curves:

$$a_0\approx1.2\cdot10^{-10}\ \text{m/s}^2,\qquad \frac{cH_0}{2\pi}=\frac{3\cdot10^{8}\cdot2.27\cdot10^{-18}}{2\pi}\approx1.1\cdot10^{-10}\ \text{m/s}^2\quad(H_0=70\ \text{km/s/Mpc})$$

**Why dark matter cannot be the mass of the quanta themselves.** If every quantum had a constant rest energy, it would dilute cosmically like matter (∝ 1/V). The measured dark-matter density (about 2.2·10⁻²⁷ kg/m³) would require about 10⁻¹⁰³ kg per 4·10⁻²⁶ m quantum. Around galaxies, however, dark matter is about a hundred thousand times denser than average, while the density of the quanta grows by only about 10⁻⁶ due to compression. This cannot form halos.

**Excluded candidate: black holes of stellar origin.** Microlensing rules them out over most mass ranges; as far as I know only the asteroid-mass window (about 10¹⁴–10¹⁹ kg) for primordial black holes remains open.

## Measured values to be verified

The following were given from memory and must be checked against sources before publication: Cassini γ, Gravity Probe B, GW170817, GW170814 polarization, Hulse–Taylor pulsar, MICROSCOPE, N_eff (Planck), GRB 090510, Timescape formulas, Super-Kamiokande proton lifetime, ALPHA-g, a₀ (MOND acceleration), the allowed mass window for primordial black holes.
