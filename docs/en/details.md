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

The technical counterpart of the [open questions](../../README.md#open-questions) in the README, with the same numbering.

### The most urgent ones

**1. Why does a gravitational wave stretch and squeeze space instead of shaking it sideways?**\
The medium currently has displacement and rotation, both vectors, so its waves are at most spin 1 in character. The measured spin 2 polarization probably needs a further, tensor-like degree of freedom (for example the quanta's own shape, A2) with its own equation of motion. [Calculations, 9.2](calculations.md#92-two-transverse-waves)

**2. If space is grainy, why does the highest-energy light not arrive late?**\
How are the quanta coupled to each other, and why is η ≲ 10⁻⁹ for a quadratic delay if ℓ₀ ≥ ~10⁻²³ m? Is there a symmetry that cancels the quadratic term? If not, the rule ℓ ∝ 1/T (A6), the minimum size or A10 has to change. [Calculations, 2](calculations.md#2-light) and [5.3](calculations.md#53-quantum-size-in-the-past-the-lower-bound)

**3. Why is space around a planet compressed in exactly the right way?**\
From which equation of motion does the rule u = 1 − 2GM/(c²r), and with it the Schwarzschild metric, follow? What produces the 1/r fall-off? Ordinary elastic displacement does not; a steady energy exchange proportional to mass does to first order, but its simplest form gives only 21.5″/century for Mercury instead of the measured 43″. [Calculations, 1.3](calculations.md#13-where-does-the-1r-come-from)

**4. How can space be both compressible and incompressible?**\
Statically the medium is compressed (A3, A4), but dynamically it is assumed to be incompressible (ν → 1/2). Then c_L → ∞ and pressure propagates instantaneously, which may also conflict with relativity. [Calculations, 3](calculations.md#3-gravitational-waves-and-rotation)

### About light and matter

**5. If light is a wave, why does it arrive in portions?**\
How does the angular momentum of the space quanta in units of ħ (A13) lead to the portions E = hf of the whole wave and to single-photon statistics? Why is the unit ħ, and why is it the same for every particle? [Calculations, 9.6](calculations.md#96-a13-and-e--hf-a-conditional-link)

**6. Why does everything fall the same way, from a feather to a planet?**\
Why are the inertial and gravitational masses of every knot equal (equivalence principle)? This does not follow from the common medium alone; the equality of the coupling has to be derived.

**7. Which knots can last, and are they the known particles?**\
Which knot types are stable under the equations of motion of the medium, and do they match the measured particle families, masses and charges?

**8. How does a charged knot create an electric field?**\
How do the knots couple to the field **φ** (Gauss's law, motion of charged matter)? What corresponds to the scalar potential Φ? Can the quantization of charge be derived from the topology of the knots? [Calculations, 9.3–9.4](calculations.md#94-maxwells-equations)

**9. Why are light and gravitational waves equally fast?**\
What leads to the relations ρ = μ/c² and ρj = γ/c² (A12)? Why do both waves propagate in the same metric, that is, why are their deflection and Shapiro delay equal? [Calculations, 9.5](calculations.md#95-a12-equal-speeds)

**10. Can a lone magnetic pole exist?**\
Does the rotation of the quanta give a compact U(1) theory with a finite-energy monopole? It does not follow from 360° periodicity alone. [Calculations, 9.7](calculations.md#97-consequences)

### About the universe

**11. Do the quanta really make clocks run slower around galaxies than in empty regions?**\
Can the Timescape model, including its ~35% clock-rate difference between walls and voids, be derived from the behaviour of the medium? [Calculations, 5.1–5.2](calculations.md#5-cosmology)

**12. If the quanta grow, why do the constants of nature not change?**\
The quanta grow while matter does not (A9), yet the fine-structure constant is constant to at least one part in a million (quasars, the Oklo reactor) and G changes by less than about 10⁻¹² per year. Which mechanism ensures this?

**13. Where does the energy go that light loses during expansion?**\
Which energy term grows by dU = +P_light·dV? It cannot be the quanta's own heat, because by A6 that also decreases. Elastic or kinetic energy would need an equation of motion for the expansion. [Calculations, 4](calculations.md#4-thermodynamics)

**14. Why does the enormous energy of empty space not affect the expansion?**\
Why does uniform vacuum energy not affect the growth of the quanta? This too needs the missing equation of motion for the expansion. [Calculations, 10](calculations.md#10-vacuum-energy)

**15. Why is there just five times as much dark matter as ordinary matter?**\
Can the ratio of 5.4 be derived from knot formation, or the acceleration threshold a₀ ≈ cH₀/2π from the growth of the quanta? [Calculations, 8](calculations.md#8-dark-matter)

### About the extremes

**16. What stops matter falling into a black hole at the boundary, and does it stay stable?**\
What dynamics ends the Schwarzschild metric at a surface r₀ > r_s, is the resulting object stable, and how strongly does it reflect waves? [Calculations, 6](calculations.md#6-black-holes)

**17. Does such a black hole "without a boundary" radiate?**\
Is there Hawking-like radiation without a horizon, and if so, at what temperature and rate? [Calculations, 7](calculations.md#7-far-future)

**18. Were gravitational waves born when the quanta appeared?**\
Did a gravitational-wave background form when the quanta appeared, with what spectrum, and can it be distinguished from inflationary B-modes?

### The big question

**19. Can QSC explain the strangeness of the quantum world?**\
How do superposition, measurement and entanglement arise from the medium? By Bell's theorem a purely local, classical medium cannot, under the usual assumptions, reproduce the measured violation of Bell inequalities, so a new element is needed.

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
