# Weak Closure of Radial Pair-Potential Gibbs States and Obstructions to Exact Realizability at Strictly Positive Spectrum

**Preprint revision · December 2026**

[Read the PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Bibliography](paper/refs.bib) · [Formal proofs](formalization/README.md)

In dimension at least two, every stationary simple point process of positive finite intensity and finite local second moments has an orthogonal average that is a weak limit of translation-ergodic Gibbs states with exactly that intensity. Smooth nonnegative radial pair potentials suffice, and the second factorial moments converge vaguely. There are also smooth moment classes with structure factor at least one in which every stationary law violates both the grand canonical and fixed-count pair Boltzmann specifications.

## Results

| Result | Statement |
| --- | --- |
| Theorem 1 | Exact intensity at every step, weak convergence of laws after averaging the target over $O(d)$, and vague convergence of second factorial moment measures. Each approximant is translation ergodic for its own potential and activity. |
| Theorem 2 | For an algebraically independent periodic template, positive upper density and membership of every pair distance in the allowed set force containment in a single isometric image. |
| Theorem 3 | The correlation $1+\alpha k*\widetilde{k}$ has a finitely dependent realization for positive intensity and $\alpha>0$. Both pair specifications with integrable negative part are excluded throughout this moment class. Small $\alpha$ gives interior points at fixed intensity. The infimum of specific relative entropy against Poisson is zero and is unattained. Potential norms diverge for same-intensity grand canonical approximants whose pair densities converge in essential supremum and whose weak limit has the target moments. |
| Appendix proposition | Every fixed finite interaction range, including zero, excludes approximation of the mean-zero dimer correlations with positive attenuation. Couplings may diverge along the sequence, and exclusions are allowed. |

## Formal proofs

The [Lean 4.19.0 / Mathlib4 v4.19.0 project](formalization/README.md) contains the declarations for all three theorems and the fixed-range proposition, with their transitive source dependencies. The proof index gives the exact-intensity resampling, positive upper density and angular-frequency entry points.

## Reproduce the finite checks

Use Python 3.12 and Lean 4.19.0 with its bundled Lake. These finite checks use Lean's bundled libraries. Run commands from the directory containing this README. The pinned numerical environment was tested on Windows with Python 3.12.8.

```powershell
py -X utf8 -m pip install -r scripts/requirements.txt
py -X utf8 -B verify.py
```

If your portable Lean installation is outside PATH, use the following command instead of the second line, assuming the portable toolchain is unpacked in this directory.

```powershell
py -X utf8 -B verify.py --bin ".\lean-4.19.0-windows\bin"
```

On Unix use `python3` in place of `py`. For separate checks, run `py -X utf8 -B lean/verify.py` (also accepts `--bin`) or `py -X utf8 -B scripts/verify.py`. Each verifier regenerates its corresponding log. The Lean verifier builds in a fresh working directory inside `lean/` and removes it on exit. The Python runner enables assertions, checks the two experiment exit codes and halts on failure.

The [finite Lean log](lean/logs/axioms.txt) reports axiom dependencies for the 30 finite certificates. The [numerical log](scripts/verify.log) records the root-set enumeration and transfer-matrix fits. Its tail column gives the largest absolute correlation from lag $R+1$ through 64, and susceptibility uses the full matrix resolvent.

## Build the preprint

The included PDF was built using Tectonic 0.17.0 and its BibTeX pass. The local bibliography style is part of the package. With Tectonic installed, run `tectonic --untrusted main.tex` from `paper/`. A first run may fetch standard TeX resources. Alternatively, in `paper/` run the commands below or upload the contents of that directory to Overleaf with `main.tex` as the main file.

```text
pdflatex -halt-on-error main.tex
bibtex main
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
```

## Citation and licenses

The citation file and tag below identify the prior v1.0.0 release. Cite the repository and the revision commit when referring to this draft.

> foundanotusedname (2026). *Weak Closure of Radial Pair-Potential Gibbs States and Obstructions to Exact Realizability at Strictly Positive Spectrum*. Preprint and reproducibility package, [v1.0.0](https://github.com/foundanotusedname/paper2-radial-gibbs-closure/releases/tag/v1.0.0). [GitHub repository](https://github.com/foundanotusedname/paper2-radial-gibbs-closure).

The manuscript and PDF are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is available under the [MIT License](LICENSE).
