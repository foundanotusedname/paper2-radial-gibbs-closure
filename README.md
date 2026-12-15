# Weak Closure of Radial Pair-Potential Gibbs States and Obstructions to Exact Realizability at Strictly Positive Spectrum

**Preprint and reproducibility package · v1.0.0 · 16 December 2026**

[Read the PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Bibliography](paper/refs.bib) · [Lean dependencies](lean/logs/axioms.txt) · [Experiment log](scripts/verify.log)

Every stationary simple point process with finite local second moments in dimension at least two can be approximated after orthogonal averaging by translation-ergodic, positive-temperature Gibbs states of smooth, finite-range radial repulsions. Exact representation can still fail. A smooth family with structure factor at least one excludes both ordinary grand canonical and fixed-count pair Boltzmann specifications.

## Results

| Result | Statement and scope |
| --- | --- |
| Theorem 1 | Exact intensity at every step, weak convergence to the orthogonally averaged law and vague convergence of second factorial moments. The potentials and activities vary. Translation ergodicity gives extremality within stationary Gibbs states. Tail triviality and individual rotational invariance remain open here. |
| Theorem 2 | For algebraically independent periodic templates, positive upper density and membership of every distance in the allowed set force containment in a single isometric image. |
| Theorem 3 | For any positive intensity and coefficient, the correlation $1+\alpha k*\widetilde{k}$ with smooth compactly supported radial probability density $k$ has a finitely dependent realization. Every stationary realization fails both pair specifications with integrable negative part. Small coefficients yield interior points. Specific relative entropy against Poisson has unattained infimum zero. |
| Theorem 3, part 4 | Potential norms diverge under same-intensity grand canonical approximation with essentially uniform convergence of pair densities and weak convergence to a law retaining the target factorial moments. Theorem 1 imposes weaker convergence on the densities. |
| Appendix A | On the integer line, no fixed interaction range approximates the mean-zero dimer correlations at any positive attenuation, even if couplings diverge. The endpoint construction is due to Kuna, Lebowitz and Speer (2007), Appendix A, Eq. (A.7). |

The order of limits in Theorem 1 is essential. At fixed template and interaction, pass to infinite volume. Then strengthen the repulsion at fixed template, select along the template sequence, and correct intensity by dilation. For a chiral rotation-invariant target the full orthogonal average gives equal weights to the target and its mirror. Radiality of the potential alone does not impose this symmetry on individual states.

> **AI-assisted research disclosure.** Under the author's direction, large language model agents were used extensively for mathematical exploration, proof drafting, literature auditing, and generation of Lean 4 and Python verification code. Lean 4.19.0 checks the finite algebraic and combinatorial certificates identified in the verification table. Most of the proofs, including all analytic and infinite-volume arguments, remain pen-and-paper proofs. The author welcomes independent expert scrutiny and feedback.

## Reproduce the checks

Use Python 3.12 and Lean 4.19.0 with its bundled Lake. The project has no external Lean dependencies. Run commands from the directory containing this README. The pinned numerical environment was tested on Windows with Python 3.12.8.

```powershell
py -X utf8 -m pip install -r scripts/requirements.txt
py -X utf8 -B verify.py
```

If your portable Lean installation is outside PATH, use the following command instead of the second line, assuming the portable toolchain is unpacked in this directory.

```powershell
py -X utf8 -B verify.py --bin ".\lean-4.19.0-windows\bin"
```

On Unix use `python3` in place of `py`. For separate checks, run `py -X utf8 -B lean/verify.py` (also accepts `--bin`) or `py -X utf8 -B scripts/verify.py`. Each verifier regenerates its corresponding log. The Lean verifier builds in a fresh working directory inside `lean/` and removes it on exit. The Python runner enables assertions, checks the two experiment exit codes and halts on failure.

| Component | Reproduced automatically | Mathematical argument |
| --- | --- | --- |
| RadialRoots | Root difference compatibility and a common sign and shift | Deformation of Gram matrices, integer counting, geometric embedding, saturation |
| Law | Finite nonnegative integer weights | Integration, tightness, infinite-volume DLR, choice of ergodic states |
| GibbsEnergy | Two-copy covariance and stable rational pair averages | Insertion identity, strict sign, Jensen bound and potential divergence |
| Canonical | Conditional covariance algebra and insertion-chain decomposition | Measure factorization, random activity, finite modifications, normalization |
| GibbsTriple | Three-site polynomial identities and odds bound | Spin conditioning, entropy rates and the fixed-range obstruction |
| Python | Root sets for motif sizes 3 through 5, twenty transfer-matrix fits for ranges 2 through 6 | Numerical examples play no role in the proofs |

The five Lean modules contain 30 named theorems. Only `propext`, `Classical.choice` and `Quot.sound` are permitted in printed axiom dependencies. The analytic arguments, including the interior and entropy claims, are proved on paper. The numerical log uses unitless spin couplings. Its tail column reports the largest absolute correlation from lag R+1 through 64. Susceptibility uses the full matrix resolvent. Floating-point values may vary slightly with the linear algebra library.

## Build the preprint

The included PDF was built using Tectonic 0.17.0 and its BibTeX pass. The local bibliography style is part of the package. With Tectonic installed, run `tectonic --untrusted paper/main.tex`. A first run may fetch standard TeX resources. Alternatively, in `paper/` run the commands below or upload the contents of that directory to Overleaf with `main.tex` as the main file.

```text
pdflatex -halt-on-error main.tex
bibtex main
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
```

## Citation and licenses

> foundanotusedname (2026). *Weak Closure of Radial Pair-Potential Gibbs States and Obstructions to Exact Realizability at Strictly Positive Spectrum*. Preprint and reproducibility package, [v1.0.0](https://github.com/foundanotusedname/paper2-radial-gibbs-closure/releases/tag/v1.0.0). [GitHub repository](https://github.com/foundanotusedname/paper2-radial-gibbs-closure).

The manuscript and PDF are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is available under the [MIT License](LICENSE).
