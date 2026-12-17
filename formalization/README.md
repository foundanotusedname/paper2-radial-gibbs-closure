# Formal proofs

This Lean 4.19.0 project uses Mathlib4 v4.19.0 at the revision
pinned in the Lake manifest. It contains the declarations indexed
below and their transitive project source dependencies.

Run these commands from this directory with the toolchain selected
by the included elan configuration. Lake uses Git to fetch the pinned
dependencies. The cache command fetches prebuilt Mathlib objects.

~~~sh
lake exe cache get
lake build
lake env lean Pilot.lean
~~~

The last command prints the axiom dependencies of each manuscript
entry point. Across those declarations the dependencies are
propext, Quot.sound and Classical.choice.

The 571 imported project modules match the SHA-256
records from the audited build selection_densityend17_0_build. The index records the
base manuscript, source hashes, and kernel audit provenance.
[Proof index and provenance](proof-index.json)

## Weak closure at exact intensity

- Paper2.Period.radial_gibbs_weak_closure · [PeriodBorelClosure.lean](Pilot/Paper2Full/PeriodBorelClosure.lean#L16)

## Containment from allowed distances

- Paper2.containment_release · [RadialUpperDensity.lean](Pilot/Paper2Full/RadialUpperDensity.lean#L56)
- Paper2.abundant_of_ball_limsup · [RadialUpperDensity.lean](Pilot/Paper2Full/RadialUpperDensity.lean#L21)
- Paper2.containment_from_distances · [Geometry.lean](Pilot/Paper2Full/Geometry.lean#L436)

## Exact obstruction at positive spectrum

- Paper2.exact_obstruction_release · [RadialAngular.lean](Pilot/Paper2Full/RadialAngular.lean#L35)
- Paper2.angularFT_eq · [RadialAngular.lean](Pilot/Paper2Full/RadialAngular.lean#L15)
- Paper2.angular_spectrum · [RadialAngular.lean](Pilot/Paper2Full/RadialAngular.lean#L27)
- Paper2.exact_obstruction · [ExactObstruction.lean](Pilot/Paper2Full/ExactObstruction.lean#L16)
- Paper2.PairProcess.autocorrelation_interior · [AutocorrelationInterior.lean](Pilot/Paper2Full/AutocorrelationInterior.lean#L33)
- Paper2.Rare.specific_infimum · [SpecificInfimum.lean](Pilot/Paper2Full/SpecificInfimum.lean#L20)

## Fixed interaction range on the integer line

- Paper2.Lattice.Interval.fixed_range_obstruction · [ZeroRange.lean](Pilot/Paper2Full/ZeroRange.lean#L80)
