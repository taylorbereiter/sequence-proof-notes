# Reproducing the checks

## Homogeneous polyhedron edge bounds

The [Gömböcedron reproduction guide](geometry/gomboc/README.md) includes standard-library checks of the lower bounds, the frozen 318-face and 4,474-face witnesses, and two geometric certification routes.

## When moving one lattice point improves a square count

Run these commands from the repository root with Python 3.10 or later. All four use the standard library. The finite disk certificates use exact integer and rational arithmetic. They certify the disk maxima and count the witness sets by completing diagonals. The two tangent programs use exact lattice geometry and floating-point evaluation of the comparison profiles.

```sh
python -B geometry/certify_more_disk_exceptions.py
python -B geometry/certify_boundary_ties.py
python -B geometry/check_exchange_profile.py
python -B geometry/check_tangent_wedges.py
```

All five witnesses beat every disk even when one may choose any subset of tied boundary points. At 3,342 points the boundary optimizer accounts for more than 471 million choices through exact dynamic programming. The tangent checks compare 192 wedges across four scales, 3,312 rounding choices and four numerical evaluations of the Fourier formula. A separate implementation compares another 16 signed angular increments. The center-area, fixed-center and optimizing-center theorems are analytic arguments. [Preprint](geometry/single-exchanges-in-lattice-disks.pdf) · [LaTeX source](geometry/single-exchanges-in-lattice-disks.tex) · [Optional figure program using NumPy and matplotlib](geometry/plot_disk_exchange.py)

A second enumeration constructs candidate circles from triples of sites and recounts the witnesses. With NumPy and Numba installed, run the following command. Its 15 selected sizes all have a witness beating every full disk. At 14 sizes the witness beats every partial boundary selection as well. The 2,407-point case distinguishes the two models. [Method and coverage proof](geometry/circumcenter-certificate.md) · [Exact input and expected counts](geometry/disk-circumcenter-results.json)

```sh
python -B geometry/certify_disk_circumcenters.py
```

## Computing the exact square maximum for large sizes

The paper gives a deterministic algorithm using the earlier thin-boundary stability proof. Its guarantee of global optimality holds for all sufficiently large sizes. No numerical cutoff is available. The standard-library Python reference uses exact integers and rationals. Its hash tables and interpreter multiplication can have different performance from the deterministic implementation analyzed in the paper.

```sh
python -B geometry/annulus_dp.py
python -B geometry/check_strict_disks.py
python -B geometry/unrestricted_square_search.py --check
python -B geometry/unrestricted_square_search.py 9 --scales power --points --compare-disk
python -B geometry/unrestricted_square_search.py 452 --scales power --compare-disk
python -B geometry/strict_disks.py 452
```

The first program checks 28,928 boundary subsets across eight windows. The second checks the strict disk sweep. The third includes a 452-point search window in which choosing four of 18 boundary sites yields 18,454 squares. The final command independently calculates the strict disk maximum of 18,453 at that size. Future calls reporting a strict advantage over the disk maximum certify an exception at their input. The 452-point comparison reproduces the earlier exception.

The optional figure program uses matplotlib. [Paper](geometry/polynomial-planar-square-maximum.pdf) · [LaTeX](geometry/polynomial-planar-square-maximum.tex) · [Figure source](geometry/plot_square_annulus.py)

## The third term and symmetry of the square maximum

The [paper](geometry/centers-of-optimal-square-disks.pdf) contains the analytic proofs. These six Python programs use the standard library. The last two compute rigorous margins for the infinite Fourier series at the four half-period centers and on all square-lattice mirror lines, respectively. The other four independently check finite cases of the identities and constructions used in the paper.

```sh
python -B geometry/check_third_term.py
python -B geometry/check_annular_squares.py
python -B geometry/check_phase_shells.py
python -B geometry/check_symmetry_orbits.py
python -B geometry/check_center_exclusion.py
python -B geometry/check_reflection_centers.py
```

The [plotting script](geometry/plot_center_profiles.py) uses NumPy and Matplotlib to regenerate the [center-profile figure](geometry/square-center-profiles.png). To rebuild the typeset paper, keep the graphic beside the [LaTeX source](geometry/centers-of-optimal-square-disks.tex) and run the following command from the repository root.

```sh
tectonic geometry/centers-of-optimal-square-disks.tex
```

## The shape and second term of the square maximum

The analytic proof is in the [paper](geometry/square-disk-stability.pdf) and its [LaTeX source](geometry/square-disk-stability.tex). The following five Python programs use the standard library. They check integral formulas, lattice scores, small boundary configurations and disk deformations. The infinite-size claims use the proofs in the paper.

```sh
python -B geometry/check_disk_profile.py
python -B geometry/check_swap_stability.py
python -B geometry/check_radial_square_identity.py
python -B geometry/check_disk_interpolation.py
python -B geometry/check_mean_disk_squares.py
```

## The asymptotic square maximum and the 452-point exception

Run these standard-library programs from the repository root.

```sh
python -B geometry/check_square_smoothing.py
python -B geometry/check_disk_constant.py
python -B geometry/certify_452.py
python -B geometry/edge_audit_452.py
python -B geometry/independent_452.py
```

The first two check finite identities from the proof and independently enclose the disk integral. The last three independently certify the bound for every circular selection of 452 points. The full asymptotic conclusion uses the analytic and combinatorial arguments in the paper. To typeset it, run Tectonic on [the LaTeX source](geometry/maximum-square-asymptotic.tex).

## Discrete square bounds

Run the two standard-library checks from the repository root.

```sh
python -B geometry/check_unrestricted_square_bound.py
python -B geometry/check_square_window_integrals.py
```

The first verifies the numerical proof margins and the Gaussian integer decomposition on exact finite configurations. The second checks cell integrals and translation errors by rational arithmetic. The mathematical arguments for unbounded point sets are in the two accompanying manuscripts.

## Planar squares and prime digit frequencies

These standard-library scripts check the finite calculations accompanying the proofs.

```sh
python -B geometry/check_square_measure.py
python -B primes/check_ten_frequency_constants.py
python -B notes/check_antihydra_blocks.py
```

## Simultaneous prime values, modal transitions and lattice walks

These Python 3 checks use the standard library. They verify the finite examples, modular factors, interval certificates and enumerations. The manuscripts prove the asymptotic statements using the cited analytic theorems.

```sh
python -B primes/check_prime_power_chain.py
python -B primes/check_simultaneous_digit_primes.py
python -B primes/check_ten_digit_minimum.py
python -B primes/check_ten_power_constant.py
python -B primes/check_balazard_transition_constants.py
python -B primes/check_balazard_transition_intervals.py
python -B notes/check_lattice_walk_diagonal.py
```

## Digital prime conditions, factor counts and circular seatings

Run from the repository root with Python 3. The scripts use the standard library. The manuscripts supply the infinite arguments and cite the analytic inputs.

```sh
python -B primes/check_conditional_digit_primes.py
python -B primes/check_balazard_jensen.py
python -B primes/check_balazard_harmonic_modes.py
python -B primes/check_two_digit_primes.py
python -B notes/check_seating_diagonals.py
python -B primes/check_section_i.py
```

## Digit permutations, prime distances and divisor matchings

Run the following commands from the repository root. The second decimal compatibility check requires SymPy. All other Python checks in this group use the standard library.

```sh
python -B primes/check_permutable_structure.py
python -B primes/check_base_four_by_orbits.py
python -B primes/check_compatible_primes.py
python -B primes/independent_compatible_counts.py
python -B primes/check_nearest_prime_bound.py
python -B primes/check_prime_residue_stopping.py
python -B primes/divisor_kernel.py --last 8
python -B primes/divisor_kernel.py --distinct --last 8
python -B primes/odd_shadow.py
```

The complete base-four classification is a single file with only Mathlib dependencies. Copy `lean/BaseFourClassification.lean` into the pinned project described below and run `lake env lean BaseFourClassification.lean`. The final line reports the axioms of the equivalence for every natural number.

Run `python -B notes/check_a113599_exact.py` and `python -B notes/check_a113599_prefix_dp.py` for the finite part of the A113599 proof. The two checks enumerate the candidates independently. The manuscript proves the formula for the infinite tail.

For Balazard's divisor injections, run `python -B primes/check_injection_thresholds.py` to reproduce the first five exact cutoffs for each of the three ranks. Run `lake env lean lean/BalazardMatching.lean` in the pinned Lean environment to check the multiplicity theorem at every rank. For the decimal prime forests, run `python -B primes/check_decimal_forest_shapes.py`. For the permutable-prime digit bound, `python -B primes/permutable_lengths.py` and `python -B primes/check_permutable_lengths_independent.py` reproduce the prime-divisor certificate using the Python standard library.

Run `python primes/check_balazard_log_concavity.py` for all 77 cutoffs and the finite block used in the all-cutoff proof. Run `lake env lean lean/BalazardLogConcavity.lean` in the pinned Lean environment for the first counterexample. The prime-descendant checks run with `python primes/check_decimal_prime_descendants.py`. The [sieve note](notes/perfect-756839/bounded-sieve.md) gives the Rust command for the full 32-bit factor search and the Python command to check its compressed divisibility certificate.

For A096352, run `python primes/check_dyadic_almost_prime_rows.py`. For A354073 and the A146542 extension, the [catalogue verification](notes/multiperfect-preimages.md) and [ordered preimage enumeration](notes/a146542-perfect-preimages.md) give commands and identify the two original input files. With the pinned Lean and Mathlib versions below, run `lake env lean lean/PerfectPreimage1279.lean` for the explicit perfect-number witness.

Most Python checks use the standard library. From the repository root, run:

```sh
python -B congruences/check_duchon.py
python -B congruences/check_a376466.py
python -B congruences/check_a376466_cartier.py
python -B congruences/check_a376466_high_levels.py
python -B congruences/check_a376466_ternary.py
python -B congruences/check_exceptional.py
python -B congruences/check_binomial_levels.py
python -B congruences/check_a079489.py
python -B congruences/check_a008978_cubic.py
python -B congruences/check_cubic_corollaries.py
python -B primes/check_sqrtprime.py
python -B primes/check_prime_sqrt.py
python -B primes/check_square_root_square.py
python -B primes/check_prime_cubes.py
python -B primes/check_bertrand_ratio.py
python -B primes/check_disjoint_bertrand.py
python -B primes/check_prime_array_limits.py
python -B primes/check_bertrand_lower_constant.py
python -B congruences/check_a362676_binary.py
python -B congruences/check_a206622_sturm.py --quick
python -B notes/check_deficient_multiplier.py
python -B primes/check_factorial_prime_ratios.py
python -B automata/check_catalog.py
python -B automata/check_line.py
python -B automata/check_triangular_spectrum.py
```

The strip-walk check `python -B notes/check_strip_walks.py` uses SymPy. The full prime-count search `python -B bounds/sun_pi_sieve.py 1000000000` uses NumPy. The perfect-power search `python -B bounds/all_powers.py 50` uses a system GMP shared library. The two bounded checks cover every eligible input through the limits in the commands. [Dependencies and finite claims](bounds/)

For the three larger A206622 certificates as well, run `python -B congruences/check_a206622_sturm.py`. The largest test uses all coefficients through degree 4,829,006.

## Lean

The checked versions were Lean 4.33.1 and Mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474`. Start in the root of a configured Lake project using these versions and copy the `.lean` files from this repository's `lean/` directory into that project root. Create `.lake/build/lib/lean/` if needed. Compile the local dependencies first.

```sh
lake env lean Duchon.lean
lake env lean LatticeGF.lean
lake env lean PartitionShift.lean
lake env lean -o .lake/build/lib/lean/SunFinite.olean SunFinite.lean
lake env lean -o .lake/build/lib/lean/SunClassifier.olean SunClassifier.lean
```

In a project that also has the [formal-conjectures revision used here](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53) built, run `lake env lean SunUpstream.lean` to verify the finite results against the upstream A237720 definitions. Run `lake env lean ProgressionPair.lean` for the elementary two-term case of progression avoidance. The infinite analytic tails in the prime manuscripts use the cited mathematical theorems in prose.
