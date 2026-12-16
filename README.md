# Quantized Spacetime Conjecture (QSC)

**Kvantált téridő-sejtés** · Arnold Lovas · December 2026 · [Magyar változat](README.hu.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25231906.svg)](https://doi.org/10.5281/zenodo.25231906)

> Space is not a passive background but a gap-free medium of finite, elastic, deformable space quanta. Gravity, light, matter and cosmic expansion all follow from the behaviour of this single medium.

This is a **conjecture**, not a proven theory. This repository describes its assumptions, illustrates typical physical situations with figures, and contains the calculations that compare its predictions with today's measurements. The code is in [`scripts/`](scripts/), the detailed derivations in [`docs/en/calculations.md`](docs/en/calculations.md), and the development of the conjecture since 2019 in [`docs/en/history.md`](docs/en/history.md).

## About the author

I am not a physicist and have no degree in physics. The conjecture is based on brainstorming, logical reasoning and inference: for seven years I have been trying to assemble a picture that answers as many phenomena as possible. The calculations were done with the help of artificial intelligence, so they may contain errors.

I am publishing it in the hope that someone who understands the field will find it interesting and take it further, correct it or refute it. I would be glad of any of the three.

## Ars poetica

I am convinced that simple, fundamental relationships may lie behind the observable complexity of the world. Applied and interacting countless times, they can create structures so complex that the simplicity of the original rules is hard to recognise.

As a programmer, I approach understanding nature as a kind of reverse-engineering task. Starting from observable phenomena, I look for the simple, shared mechanisms from which the present workings of the world might be derived.

The aim of QSC is therefore not to create new, mutually independent laws of physics, but to examine whether space, time, matter and their interactions can be traced back to a single fundamental structure and a few simple operating rules.

The project is not a finished physical theory but an open, continuously evolving investigation along this idea.

## In short

- QSC reproduces all Solar System tests of gravity exactly: Mercury's perihelion advance (42.98″/century), light deflection (1.751″) and the Shapiro delay.
- It explains the accelerating expansion without dark energy: clocks run slower in matter-rich regions (walls) than in voids. On 1580 Pantheon+ supernovae this falls short of the standard model by only Δχ² = 6.3.
- Light and gravitational waves are two vibration modes of the same medium. Maxwell's equations and the relation E = hf can both be derived from the rotation of the quanta.
- It makes several new predictions not contained in the standard model, and no calculation conflicts with a measured value.

## Two ways to read this

- **If you are interested in the idea:** [Familiar concepts through QSC](#familiar-concepts-through-qsc) and [Testable predictions](#testable-predictions) present the conjecture without formulas, at popular-science level.
- **If you also want the numbers:** the [In detail](#in-detail-numbers-and-derivations) part runs from the assumptions through the illustrated typical situations to the comparison with measured values. Full derivations are in [`docs/en/calculations.md`](docs/en/calculations.md), the calculation scripts in [`scripts/`](scripts/).

## What does "quantum" mean here?

In QSC, a quantum is an elementary structural unit of space. The conjecture is based on the idea that space is not continuous but made of discrete units. These are not particles located in space, but the constituents of space itself.

Quantization therefore refers to the structure of space, not to a quantum-mechanical presupposition. The long-term goal is to examine whether quantum mechanics and macroscopic physics can be traced back to the same simple physical principles.

## Familiar concepts through QSC

This section uses concepts known from popular science to show where QSC thinks differently. Each point says what today's physics holds and what QSC proposes. Formulas and derivations are further down and in the [`docs/`](docs/) folder.

**Space and spacetime.** *Today's physics:* in general relativity spacetime is continuous and mass curves it. *QSC:* space consists of tiny, elastic space quanta that fit together without gaps. "Curvature" is their compression: near a mass the quanta are smaller and pass vibration on more slowly. It gives the same numbers as Einstein's theory (Mercury's orbit, light deflection), only with an intuitive picture.

**Matter and mass.** *Today's physics:* matter consists of elementary particles moving through space. *QSC:* matter is a knot of space, that is, tightly compressed and twisted quanta. This is why all bodies fall the same way (equivalence principle): they are all made of the same medium. E = mc² is the deformation energy stored in the knot.

**Time and time dilation.** *Today's physics:* time is part of spacetime and runs slower in strong gravity. *QSC:* time is the rate at which the quanta pass vibration on to each other. In compressed quanta it is slower. This is gravitational time dilation, which has to be corrected for daily in GPS satellite clocks.

**Gravity.** *Today's physics:* in Einstein's theory bodies follow the "straightest" path in curved spacetime. *QSC:* there is constant vibration inside a body. On the side facing a large mass it is slower, so the body turns that way, just as light bends towards a slower medium. Newton's law follows exactly.

**Light: wave or particle?** *Today's physics:* light has a dual nature: it interferes like a wave, but is absorbed in portions, photons (photoelectric effect). *QSC:* **light is purely a wave**, the wave of the space quanta's own rotation. The particle-like behaviour belongs not to light but to space: the rotation of a space quantum can only change in units of ħ (Planck's constant), so the energy of light can only be handed over in portions of E = hf. Planck's constant thus gets a physical meaning: the smallest unit of rotation of a space quantum.

**Electromagnetism.** *Today's physics:* electric and magnetic fields are independent fields described by Maxwell's equations. *QSC:* both are the rotation of the quanta. The electric field is the rate of rotation, the magnetic field is its vortex. Maxwell's equations follow exactly; for a rotationally elastic medium James MacCullagh showed this as early as 1839.

**Gravitational waves.** *Today's physics:* ripples of spacetime, measured by LIGO since 2015. *QSC:* a shear wave in the same medium: the quanta alternately stretch and flatten. Since light and gravitational waves are carried by the same medium, they travel at exactly the same speed. This was measured in 2017 in a neutron-star collision.

**Expansion and dark energy.** *Today's physics:* the expansion of the universe is accelerating, driven by an unknown dark energy making up about 69% of the universe. *QSC:* the quanta slowly grow and cool; their number does not change. There is no dark energy: the acceleration is apparent, because clocks run slower in matter-rich regions than in empty ones (the idea of the Timescape model).

**Redshift.** *Today's physics:* light from distant galaxies is stretched by the expansion. Where its energy goes is a delicate question. *QSC:* light stretches together with the quanta, and its energy is not lost: it does work on the growing quanta.

**Vacuum energy.** *Today's physics:* according to quantum theory empty space has an enormous energy that would gravitate about 10¹²³ times more strongly than what we see. This is perhaps the worst prediction in physics. *QSC:* gravity follows *differences* in compression. Uniform vacuum energy compresses nothing, so it does not gravitate.

**Black holes.** *Today's physics:* nothing gets out from beyond the event horizon, there is a singularity at the centre, and Hawking radiation raises the possibility that information is lost. *QSC:* there is no crossable horizon and no singularity. The quanta flatten into layers of almost zero thickness; light gets out but is extremely stretched, and information is preserved. Prediction: gravitational-wave echoes after mergers.

**Dark matter.** *Today's physics:* galaxies rotate faster than their visible matter allows; this is attributed to invisible matter (about 27%). *QSC:* there are two possibilities. Either simple knots without charge (twist), which light does not interact with. Or a quantum-size effect at the edges of galaxies, where gravity is already very weak.

**Quantum physics and relativity.** *Today's physics:* the two theories cannot be reconciled; this is the open problem of quantum gravity. *QSC:* both are the behaviour of the same medium. Gravity is the compression of the quanta, light and electromagnetism are their rotation, and the portions come from the unit of rotation. An explanation of superposition and entanglement is still missing.

## Testable predictions

Each point says what today's physics expects, what QSC expects, and which measurement can decide.

**1. The proton never decays.** *Today's physics:* according to grand unified theories, the proton decays over an extremely long time, at least 10³⁴ years. Japan's Super-Kamiokande has not seen a single decay so far. *QSC:* the proton is a knot that only an antiproton can untie, so it never decays on its own. *Test:* the coming, much larger Hyper-Kamiokande. If it sees proton decay, this part of QSC fails.

**2. Antimatter falls exactly like matter.** *Today's physics:* Einstein's theory expects the same; in 2023 CERN's ALPHA-g experiment showed that antihydrogen falls down. *QSC:* antimatter is a mirror-twisted knot of the same medium, so it must fall in exactly the same way. *Test:* more precise ALPHA-g, AEgIS and GBAR measurements. This does not distinguish the two theories, but any difference would refute QSC.

**3. The Hubble constant depends on the direction we look.** *Today's physics:* nearby stars give about 73 km/s/Mpc for today's expansion rate, the background radiation about 67. This is the "Hubble tension", which has no accepted explanation. *QSC:* where light crosses many empty regions, expansion appears faster, so the measured value depends on the environment along the line of sight. *Test:* comparing Hubble constants measured in different directions and environments.

**4. Gravitational-wave echoes after black-hole mergers.** *Today's physics:* after a merger the signal dies away smoothly, and nothing follows. *QSC:* if the quanta have a minimum size, the black hole's surface partly reflects the wave, and for stellar-mass black holes faint echoes arrive 0.04–0.5 seconds later. *Test:* open LIGO–Virgo–KAGRA data. Such claims have been made, but none is confirmed.

**5. No primordial gravitational-wave background.** *Today's physics:* in the most popular model, inflation, gravitational waves left over from the earliest moments would show in the polarization of the background radiation (B-modes). *QSC:* inflation is not needed, and no such background can remain from before the quanta appeared. *Test:* BICEP/Keck, Simons Observatory, LiteBIRD. If primordial B-modes are found, QSC is in serious trouble.

**6. The highest-energy light is slightly slower.** *Today's physics:* the speed of light is exactly the same at every energy. *QSC:* because of the lattice structure of space, the shortest-wavelength light is slightly slower, with a delay growing as the square of the energy. *Test:* arrival times of photons from distant gamma-ray bursts (LHAASO, CTA). Current measurements limit the quanta to at most 4·10⁻²⁶ m.

**7. The twisting by the rotating Earth may differ from Einstein.** *Today's physics:* a rotating body drags spacetime along (frame dragging) by a precisely defined amount. *QSC:* if the shear and compression properties of the quanta are independent, this ratio may differ slightly. *Test:* more precise measurements by the LARES-2 satellite.

**8. Dark-matter particles can only have certain masses** (if dark matter consists of knots). *Today's physics:* candidate particles may have almost any mass over a wide range. *QSC:* only discrete masses corresponding to stable knot types are possible. *Test:* XENONnT, LZ and other underground detectors.

**9. The acceleration threshold of galaxies changes with cosmic expansion** (if dark matter is a quantum-size effect). *Today's physics:* galaxy rotation shows a characteristic acceleration threshold that, curiously, almost exactly equals a value built from the expansion rate. In the standard model this is a coincidence. *QSC:* it is not a coincidence, because the same medium is responsible for both. So in the past, when expansion was faster, the threshold was different. *Test:* rotation curves of very distant galaxies (JWST, ALMA).

**10. Magnetic monopoles exist.** *Today's physics:* every magnet has two poles; no one has found an isolated north or south pole, although several unified theories predict one. *QSC:* the rotation of the quanta returns to itself after 360°. In such "closing" rotation charge must be quantized, and isolated magnetic poles (twist knots) must exist. *Test:* CERN's MoEDAL experiment and IceCube.

**11. Light and gravitational waves "feel" the graininess of space in the same way.** *Today's physics:* they are two different things, and nothing predicts a common deviation. *QSC:* both run on the same lattice, so if a lattice-induced delay is ever measured for one, the other must give the same quantum size. *Test:* events seen both in light and in gravitational waves, like the 2017 neutron-star collision.

## Timeline

```mermaid
timeline
    title The universe according to QSC
    at most ~1 s : Space quanta appear (if they are ~4·10⁻²⁶ m today)
    ~3 minutes : Light elements form
    ~380 thousand years : Background radiation is released
    13–15 billion years : Today (age measured in the walls)
    ~410 billion years : Quanta reach the size of a proton (earliest)
    ~750 billion years : Visible light falls silent (earliest)
```

---

## In detail: numbers and derivations

This part is for readers who also want the exact assumptions, formulas and measured values. This is what makes the conjecture checkable.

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
| A11 | The quanta can rotate without friction: their energy depends only on the vorticity of the rotation, not on the rotation itself. |
| A12 | The inertia of the medium comes from its own elastic energy (ρ = μ/c²). |
| A13 | The rotation (angular momentum) of a space quantum can only change in units of ħ. |

The exact shape, absolute size and elastic constants of the quanta are deliberately left open. The figures are illustrations, not the true geometry of the quanta.

## Typical situations

### 1. Empty space (Vacuum II)

![Empty space](abrak/en/01-vakuum.svg)

Space quanta in equilibrium, fitting together without gaps. The irregular cells indicate that there is no preferred lattice direction. Measurements limit today's quantum size to at most about 4·10⁻²⁶ m.

### 2. Body at rest

![Body at rest](abrak/en/02-nyugvo-test.svg)

Matter is a dense, twisted knot of the medium. Around it the quanta flatten towards the body: ever thinner layers radially, unchanged width tangentially. The radial size ratio is

$$\frac{\ell}{\ell_\infty}=1-\frac{2GM}{c^2r}$$

### 3. Rotating body

![Rotating body](abrak/en/03-forgo-test.svg)

A rotating body twists the surrounding quanta. The twist falls off as 1/r³, the distance dependence of Lense–Thirring precession (frame dragging). Gravity Probe B measured about 37 milliarcseconds per year.

### 4. Why a stone falls

![Why a stone falls](abrak/en/04-eses.svg)

Inside the stone there is a continuous oscillation. On the side facing the large body, excitation transfer is slower in the compressed quanta, so the stone turns towards the slower side, just as a wave bends towards a slower medium. If the rate is proportional to the square root of the radial size ratio, Newton's law follows exactly:

$$\vec g=-\frac{c^2}{2}\nabla\ln u\quad\Rightarrow\quad g=\frac{GM}{r^2}$$

### 5. Light passing a body

![Light passing a body](abrak/en/05-feny-elhajlas.svg)

The speed of light is the product of quantum size and transfer rate. Both are smaller near the body, so light slows down and bends towards it. At the Sun's limb this gives 1.751″, exactly the measured value. Locally we always measure c, because rulers and clocks shrink and slow by the same amount.

### 6. Gravitational wave

![Gravitational wave](abrak/en/06-gravitacios-hullam.svg)

An orbiting pair emits a shear wave: it alternately stretches the quanta in one direction and squeezes them in the other (+ and × polarizations). A compression ("breathing") wave cannot propagate, because it would be faster than light. Vacuum II is therefore dynamically incompressible.

### 7. Thermodynamics of space

![Thermodynamics of space](abrak/en/07-termodinamika.svg)

A quantum spends its own heat on growing. This is an adiabatic process from which the rule ℓ ∝ 1/T follows:

$$dU=-P\,dV\;\Rightarrow\;T\cdot\ell=\text{const}$$

### 8. Cosmic expansion

![Cosmic expansion](abrak/en/08-tagulas.svg)

The number of quanta does not change, only their size grows. Matter does not follow the growth, so clocks run slower in matter-rich walls than in voids. Measured with our clocks, this looks like accelerating expansion. The universe therefore has two ages: about 13–15 billion years in the walls and about 17–19 billion years averaged over space.

### 9. Black hole

![Black hole](abrak/en/09-fekete-lyuk.svg)

The quanta flatten onto the surface like onion layers. Their thickness tends to zero but never reaches it. Light escapes but is stretched so much that the black hole looks dark. If the quanta have a minimum size, gravitational-wave echoes appear 0.04–0.5 s after a merger (for stellar-mass black holes).

### 10. Matter and antimatter

![Matter and antimatter](abrak/en/10-annihilacio.svg)

Antimatter is the mirror-twisted knot. When the two meet they untie each other, and the stored deformation energy (E = mc²) leaves as waves. Charge is the number of twists, so it can only be an integer.

### 11. Far future

![Far future](abrak/en/11-tavoli-jovo.svg)

The quanta keep growing, while matter remains an island of small quanta. Only waves longer than the quantum size can travel through a lattice, so gamma, X-ray, visible and radio radiation fall silent in turn. Space's own thermal radiation, however, always propagates. Black-hole evaporation may stop before the hole is gone.

### 12. Light and electromagnetism

![Light and electromagnetism](abrak/en/12-elektromagnesesseg.svg)


The quanta can change in two ways: they can shear and they can rotate. The wave of shear is the gravitational wave (spin 2), the wave of rotation is light (spin 1). Exactly Maxwell's equations follow from the rotational part: the electric field is the rotation rate of the quanta, the magnetic field is the vorticity of the rotation.

$$\mathbf E\propto-\dot{\boldsymbol\varphi},\qquad \mathbf B\propto\nabla\times\boldsymbol\varphi$$

- Because the quanta rotate without friction (A11), the photon is massless, and rotating neutral bodies have no magnetic field.
- Because inertia comes from elastic energy (A12), light and gravitational waves travel at exactly the same speed.
- Because rotation changes in portions of ħ (A13), the energy of light also comes in portions: E = hf. The portions are a property of space, not of light, and Planck's constant is the smallest unit of rotation of a space quantum.

Details: [`docs/en/calculations.md`, section 9](docs/en/calculations.md#9-light-and-electromagnetism).

## Dark matter: two possible explanations

QSC allows two explanations. Measurements can decide between them, and both might be true.

**(A) Uncharged elementary knots.** Dark matter consists of the simplest uncharged knots of the quantum medium: building blocks more elementary than hydrogen, which, having no charge, could not take part in forming hydrogen and other atoms. They gravitate because they compress space, but they carry no twist, so they do not interact with light (the rotation wave of the quanta) and can pass through each other. They must be heavy (slow) enough for galaxies to form. They are not leftover pieces of ordinary matter (protons, electrons): the amount of those is fixed at about 5% by the light-element abundances and the background radiation, while dark matter is about 27%.

**(B) Quantum-size effect.** There is no separate dark matter: at the edges of galaxies, where compression is very weak, the cosmic growth of the quanta becomes comparable to it, and from outside this looks like extra gravity. The acceleration threshold seen in galaxy rotation (a₀ ≈ 1.2·10⁻¹⁰ m/s²) almost exactly matches the value built from the expansion rate:

$$\frac{c\,H_0}{2\pi}\approx1.1\cdot10^{-10}\ \text{m/s}^2$$

In the standard model this is a coincidence; in QSC it would be natural, because the same medium is responsible for expansion and for gravity.

| | (A) knots | (B) quantum-size effect |
| --- | --- | --- |
| Galaxy rotation | works | works very well |
| Bullet Cluster (mass separates from gas) | works | hard to explain |
| Peaks of the background radiation | works | hard to explain |
| New matter needed | yes | no |

## What does it explain?

In today's physics many of the following are separate assumptions. In QSC they all follow from the same medium:

| Phenomenon | QSC explanation | Assumption |
| --- | --- | --- |
| Newtonian attraction and the relativistic Solar System tests | excitation transfer slows down in compressed quanta | A4, A5 |
| All bodies fall the same way | all matter is a knot of the same medium | A10 |
| Cooling of the background radiation | the quanta spend their heat on growing | A6 |
| Where the energy of light goes in redshift | light does work on the growing quanta: the energy is not lost but goes into their growth | A6 |
| Accelerating expansion without dark energy | clocks run slower in walls than in voids | A5, A9 |
| Vacuum energy does not gravitate | it is uniform, so it compresses nothing | A4 |
| Gravitational waves have only two polarizations | the medium is dynamically incompressible | A8 |
| Light and gravitational waves: spin 1 and spin 2 | rotation and shear | A7 |
| Maxwell's equations | the rotation wave of the quanta | A7, A11 |
| The photon is massless, rotating planets have no magnetic field of their own | the quanta rotate without friction | A11 |
| Light and gravitational waves travel at exactly the same speed | inertia comes from elastic energy | A12 |
| Light comes in portions (E = hf) | the rotation of the quanta changes in units of ħ | A13 |
| Charge is an integer | the number of twists is an integer | A10 |
| Black holes without information loss | nothing crosses the horizon | A1, A5 |

## Predictions and measurements

| Quantity | QSC prediction | Standard / measured | Relation |
| --- | --- | --- | --- |
| Mercury perihelion advance | 42.98″/century | 42.98 ± 0.04″ | agrees |
| Light deflection at the Sun's limb | 1.751″ | 1.75″ | agrees |
| Shapiro delay (γ) | 1 | 1 ± 2·10⁻⁵ | agrees |
| Geodetic precession (Gravity Probe B) | 6606 mas/yr | 6602 ± 18 | agrees |
| Frame dragging (Gravity Probe B) | ~39 mas/yr | 37.2 ± 7.2 | agrees, with a condition |
| Speed of gravitational waves | c (A12) | c (10⁻¹⁵) | agrees |
| Gravitational-wave polarization | only + and × | only + and × | agrees, with a condition |
| Speed of light vs. gravitational waves | exactly equal (A12) | equal to within 10⁻¹⁵ | agrees |
| Photon mass | 0 (A11) | < 10⁻¹⁸ eV | agrees |
| Magnetic field of a rotating neutral body | none (A11) | none | agrees |
| Energy of a portion of light | E = ħω (A13) | E = hf | agrees |
| Gravitational effect of vacuum energy | none (uniform, compresses nothing) | ~10¹²³ times smaller than predicted | agrees |
| Magnetic monopole | must exist | not found | testable |
| Cooling of the background radiation | T ∝ (1+z) | T ∝ (1+z) | agrees |
| Age of the universe (walls) | 13–15 billion years | 13.8 billion years | agrees |
| Age of the universe (space average) | 17–19 billion years | a single age | new prediction |
| Dark energy | 0% | 69% | differs |
| Clock-rate difference between walls and voids | ~35% | ~10⁻⁵ | new prediction |
| Size of a space quantum today | 1.6·10⁻³⁵ – 4·10⁻²⁶ m | continuous space | new prediction |
| Black-hole horizon | no crossing, information preserved | crossing | difference in principle |
| Gravitational-wave echoes | 0.04–0.5 s | none confirmed | testable |

Some measured values still need to be checked against sources; see the end of [`docs/en/calculations.md`](docs/en/calculations.md).

## Open questions

- What produces the 1/r fall-off of the compression? Ordinary elastic displacement does not; a steady energy exchange proportional to mass does.
- Can the ~35% clock-rate difference between walls and voids be derived?
- Why are the constants of nature stable? The quanta grow while matter does not (A9), yet the fine-structure constant is constant to at least one part in a million (quasars, the Oklo reactor) and G changes by less than about 10⁻¹² per year. This needs an explanation, for example that matter always measures itself against the local quanta.
- Which knot types are stable, and do they match the measured particle families?
- Why is ħ the unit of rotation of the space quanta, and why is it the same for every particle? Can the quantization of charge be derived from the topology of the knots?
- Can the dark-to-ordinary matter ratio of 5.4 be derived from knot formation, or the threshold a₀ ≈ cH₀/2π from the growth of the quanta?

## Reproducing the results

```bash
pip install mpmath numpy scipy pandas sympy
python scripts/gravitacio.py          # Mercury perihelion and light deflection
python scripts/szupernova.py <path>   # Pantheon+ fits (see scripts/README.md)
python scripts/elektromagnesesseg.py  # light as a rotation wave, Maxwell, E = hf
python scripts/abrak.py               # regenerate the figures
python scripts/abrak_en.py            # English versions of the figures
```

## Contributing

The aim of the conjecture is not to prove its author right but to find out whether it is true. Anyone may freely take it further, calculate it or refute it. Especially welcome:

- comparing the predictions with real data (echo searches, environment dependence of the Hubble constant);
- working out the 1/r compression and the knot types mathematically;
- deriving the quantization of charge and the rotation unit ħ from the topology of the knots;
- reporting errors in the calculations.

Comments, refutations and corrections are welcome as issues or pull requests.

## Citation and licence

Text and figures are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), the code under MIT. For citation see [`CITATION.cff`](CITATION.cff) or use the DOI [10.5281/zenodo.25231906](https://doi.org/10.5281/zenodo.25231906), which always points to the latest version.
