# QSC – details

[← Back to the introduction](../../README.md) · [Magyar változat](../reszletek.md)

This file is for readers who also want the exact assumptions, formulas and measured values. The popular introduction is the [README](../../README.md), the full derivations are in [`calculations.md`](calculations.md), and the calculation scripts are in [`scripts/`](../../scripts/).

## Assumptions

| Label | Assumption |
| --- | --- |
| A1 | Space consists of gap-free, elastic, deformable space quanta. Matter-free space is **Vacuum II**. |
| A2 | Every quantum has a volume, a shape (compression, shear, twist) and a temperature. |
| A3 | Matter displaces and deforms the quanta: they are more compressed near a body. |
| A4 | Gravity arises only from this compression: everything moving through the quanta follows the deformation. |
| A5 | Fundamental time is the rate of excitation transfer, which is slower in compressed quanta. |
| A6 | The size of the quanta is inversely proportional to their temperature, and they spend their heat on growing. |
| A7 | Light is a wave of the quanta's own rotation; a gravitational wave is a wave of their shear. |
| A8 | A gravitational wave is a propagating deformation; a rotating body shears and twists the quanta. |
| A9 | Material structures do not follow the growth of the quanta. |
| A10 | Matter is a stable, compressed and twisted **knot** of the quantum medium. |
| A11 | The quanta can rotate freely, with nothing to turn them back: their energy depends only on the vorticity of the rotation, not on the rotation itself. |
| A12 | The inertia of the medium comes from its own elastic energy (ρ = μ/c²). |
| A13 | The rotation (angular momentum) of a space quantum can only change in units of ħ. *(To be examined: E = hf has not been derived from it.)* |

The exact shape, absolute size and elastic constants of the quanta are deliberately left open. The figures are illustrations, not the true geometry of the quanta.

## Formulas behind the figures

The relations that belong to the [figures in the README](../../README.md#in-pictures-typical-situations). Here r is the areal radius, u = 1 − 2GM/(c²r), and ℓ is the size of a quantum.

| Figure | Relation | Note | Derivation |
| --- | --- | --- | --- |
| 1. Empty space (Vacuum II) | ℓ₀ ≥ ~1.1·10⁻²³ m | with A6, A10 and ℓ_min = Planck length | [5.3](calculations.md#53-quantum-size-in-the-past-the-lower-bound) |
| 2. Body at rest | ℓ/ℓ∞ = √u radially, unchanged tangentially | assumption (Schwarzschild metric) | [1.1](calculations.md#11-the-metric) |
| 3. Rotating body | twist ∝ 1/r³ | Lense–Thirring precession (frame dragging); Gravity Probe B: 37.2 ± 7.2 mas/yr | [3](calculations.md#3-gravitational-waves-and-rotation) |
| 4. Why does a stone fall? | g = −(c²/2)·∇u, magnitude GM/r² | redshift-weighted acceleration; the local value is GM/(r²√u) | [1.1](calculations.md#11-the-metric) |
| 5. Light passing a body | speed seen from afar = size × rate ≈ c·(1 − 2GM/(c²r)) | isotropic description, weak field; 1.751″ at the Sun's limb | [2](calculations.md#2-light) |
| 6. Gravitational wave | the measured + and × polarizations are spin 2, the shear wave of the medium is spin 1 | **conflicts**; the absence of a compression wave is an assumption | [9.2](calculations.md#92-two-transverse-waves) |
| 7. Why does space cool? | dU = −P·dV, U = aT⁴V, P = U/3V ⇒ T·ℓ = const | adiabatic, radiation-like heat (assumption) | [4](calculations.md#4-thermodynamics) |
| 8. Cosmic expansion | clock-rate difference ~35% | taken from the Timescape model | [5.2](calculations.md#52-age-of-the-universe-walls-and-voids-picture) |
| 9. Black hole | u_min = (ℓ_min/ℓ∞)² ≤ 2.3·10⁻²⁴; echo ≥ 0.011–0.15 s (10–142 solar masses) | non-rotating body; the absence of a horizon is an assumption, the Schwarzschild metric would allow crossing | [6](calculations.md#6-black-holes) |
| 10. Matter and antimatter | E = mc²; charge = the (signed) number of twists | the coupling of knots to the electromagnetic field (Gauss's law) is not worked out | [9.4](calculations.md#94-maxwells-equations) |
| 11. Far future | condition for propagation: λ₀ > πℓ | for the simplest lattice, as an illustration; evaporation has not been calculated for the horizonless version | [7](calculations.md#7-far-future) |
| 12. Light and electromagnetism | **E** ∝ −∂**φ**/∂t, **B** ∝ ∇×**φ**; energy/angular momentum = ω for a circularly polarized wave | **φ** is the rotation of the quanta; photon mass 0 (A11), equal wave speeds (A12); the general E = hf is not derived | [9.3–9.6](calculations.md#9-light-and-electromagnetism) |

## What does it explain?

In today's physics many of the following are separate assumptions. QSC tries to trace them all back to the same medium. The table shows the proposed explanations and the assumptions behind them, not finished proofs:

| Phenomenon | QSC explanation | Assumption |
| --- | --- | --- |
| Newtonian attraction and the relativistic Solar System tests | excitation transfer slows down in compressed quanta | A4, A5 and the assumed u(r) |
| All bodies fall the same way | all matter is a knot of the same medium; equal coupling still has to be shown | A10 |
| Cooling of the background radiation | the quanta spend their heat on growing | A6 |
| Where the energy of light goes in redshift | light does work on the growing quanta; how the medium takes this up is open | A6 |
| Accelerating expansion without dark energy | clocks run slower in walls than in voids | A5, A9 |
| Vacuum energy does not gravitate | it is uniform, so it compresses nothing; its effect on expansion is open | A4 |
| Gravitational waves have no compression polarization | the medium is dynamically incompressible (assumed) | A8 |
| Light is spin 1 | the rotation of the quanta is a vector | A7 |
| Gravitational waves are spin 2 | **no explanation**, open problem | — |
| Maxwell's equations in vacuum | the rotation wave of the quanta | A7, A11 |
| The photon is massless, mere mechanical rotation creates no magnetic field | the quanta can rotate freely | A11 |
| Light and gravitational waves travel at exactly the same speed | inertia comes from elastic energy | A12 |
| Light comes in portions (E = hf) | **not derived**; conditional link to the quanta's rotation in units of ħ | A13 |
| Charge is an integer | the number of twists is an integer | A10 |
| Black holes without information loss | nothing crosses the horizon (assumed) | — |

## Predictions and measurements

| Quantity | QSC prediction | Standard / measured | Relation |
| --- | --- | --- | --- |
| Mercury perihelion advance | 42.98″/century | 42.98 ± 0.04″ | agrees |
| Light deflection at the Sun's limb | 1.751″ | 1.75″ | agrees |
| Shapiro delay (γ) | 1 | 1 ± 2·10⁻⁵ | agrees |
| Geodetic precession (Gravity Probe B) | 6606 mas/yr | 6602 ± 18 | agrees |
| Frame dragging (Gravity Probe B) | ~39 mas/yr | 37.2 ± 7.2 | agrees, with a condition |
| Speed of gravitational waves | c (A12) | c (10⁻¹⁵) | agrees |
| Gravitational-wave polarization | vector (spin 1) in the medium as described | tensor (+ and ×) | **conflicts**, open |
| Speed of light vs. gravitational waves | exactly equal (A12) | equal to within 10⁻¹⁵ | agrees |
| Photon mass | 0 (A11) | < 10⁻¹⁸ eV | agrees |
| Magnetic field from mere mechanical rotation, without currents | none (A11) | no such effect known | agrees |
| Energy of a portion of light | ħω, if the angular momentum of the circularly polarized wave changes by ħ | E = hf | conditional, open |
| Gravitational effect of vacuum energy | none (assumed) | ~10¹²³ times smaller than predicted | open, needs an expansion equation |
| Magnetic monopole | open whether the medium allows it | not found | open |
| Cooling of the background radiation | T ∝ (1+z) | T ∝ (1+z) | agrees |
| Age of the universe (walls) | 13–15 billion years | 13.8 billion years | agrees |
| Age of the universe (space average) | 17–19 billion years | a single age | new prediction |
| Dark energy | 0% | 69% | differs |
| Clock-rate difference between walls and voids | ~35% | ~10⁻⁵ | new prediction |
| Size of a space quantum today | ≥ ~10⁻²³ m (A6, A10, ℓ_min = Planck length) | continuous space | conditional; the upper limit is only an order of magnitude (~10⁻²¹ m) |
| Delay of high-energy light | open, because the propagation law is missing | not found; η·ℓ₀² ≲ 1.4·10⁻⁵⁵ m² | compatible if η ≲ 10⁻⁹; needs an explanation |
| Black-hole horizon | no crossing, information preserved | crossing | difference in principle |
| Gravitational-wave echoes (10–142 solar masses) | ≥ 0.011–0.15 s if ℓ_min is the Planck length | none confirmed | testable |

The first four rows follow from the assumed Schwarzschild metric, so they do not distinguish QSC from general relativity. The wall and space-average ages and the clock-rate difference are results of the Timescape model.

Some measured values still need to be checked against sources; see the end of [`calculations.md`](calculations.md).

## Technical open questions

- **Why does the graininess of space not slow light?** Because of the age of protons, the quanta are at least ~10⁻²³ m today. On a simple regular lattice with quanta of this size, high-energy light would be measurably late, but gamma-ray bursts show no such delay. The wave must therefore pass from one quantum to the next almost without distortion, and this has to be derived from the interaction of the quanta. If that fails, the rule ℓ ∝ 1/T, the minimum size or A10 has to change. Details: [calculations, 5.3](calculations.md#53-quantum-size-in-the-past-the-lower-bound).
- **How do gravitational waves become spin 2?** The medium currently has displacement and rotation, both vectors, so its waves are at most spin 1 in character. The measured polarization probably needs a further, tensor-like degree of freedom (for example the quanta's own shape, see A2) with its own equation of motion. This is the most pressing gap in the conjecture.
- From which equation of motion does the rule u = 1 − 2GM/(c²r), and with it the Schwarzschild metric, follow? Both are currently assumptions.
- How can the medium be both compressible (gravity is compression) and dynamically incompressible (no compression wave)?
- How do the knots act on the electromagnetic field (Gauss's law, motion of charged matter)?
- What prevents the horizon from being crossed, and is the resulting object stable?
- Can the Timescape model be derived from the behaviour of the quanta?
- Why do light and gravitational waves have the same speed, and why do they bend equally near a mass?
- How are the quanta connected to each other, and does this cause any measurable deviation for light or gravitational waves?
- Where in the medium does the energy go that light gives up during expansion?
- Does the rotation of the quanta allow magnetic monopoles?
- Why does uniform vacuum energy not affect the growth of the quanta?
- Why do all knots fall the same way, that is, why are their inertial and gravitational masses equal?
- Does a horizonless black hole radiate, and if so, how fast?
- Could a gravitational-wave background have formed when the quanta appeared?
- What produces the 1/r fall-off of the compression? Ordinary elastic displacement does not; a steady energy exchange proportional to mass does to first order, but its simplest form gives only 21.5″/century for Mercury instead of the measured 43″.
- Can the ~35% clock-rate difference between walls and voids be derived?
- Why are the constants of nature stable? The quanta grow while matter does not (A9), yet the fine-structure constant is constant to at least one part in a million (quasars, the Oklo reactor) and G changes by less than about 10⁻¹² per year. This needs an explanation, for example that matter always measures itself against the local quanta.
- Which knot types are stable, and do they match the measured particle families?
- How does the rotation of space quanta in units of ħ lead to the portions of the whole light wave (E = hf) and to the behaviour of single photons?
- Why is ħ the unit of rotation of the space quanta, and why is it the same for every particle? Can the quantization of charge be derived from the topology of the knots?
- Can the dark-to-ordinary matter ratio of 5.4 be derived from knot formation, or the threshold a₀ ≈ cH₀/2π from the growth of the quanta?

## Reproducing the results

```bash
pip install mpmath numpy scipy pandas sympy
python scripts/gravitacio.py          # Mercury perihelion, light deflection, accelerations
python scripts/fekete_lyuk.py         # light escape, fading, echoes
python scripts/kvantummeret.py        # bounds on the quantum size and the numbers that follow
python scripts/szupernova.py <path>   # Pantheon+ fits (see scripts/README.md)
python scripts/elektromagnesesseg.py  # light as a rotation wave, Maxwell, energy/angular momentum
python scripts/abrak.py               # regenerate the figures
python scripts/abrak_en.py            # English versions of the figures
```
