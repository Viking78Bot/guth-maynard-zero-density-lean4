# Formal Reduction & Layer-by-Layer Proof Chain for Guth-Maynard Zero-Density (`30/13`)

Lean 4 (`leanprover/lean4:v4.33.1`) formalization of a 30-layer deductive reduction and step-proof chain for the Guth-Maynard (`2024`) large-value and zero-density estimate (`30/13` exponent, `DensityHypothesis.guth_maynard_zero_density`), together with companion `ForMathlib` modules on Dirichlet polynomial large values, Montgomery-Halasz operator-Gram duality, Selberg quadratic forms, and colossally abundant prime-support closure.

Every theorem and step proof compiles with **zero `sorryAx`**, **zero custom `axiom` declarations**, and **zero `native_decide`**, relying strictly on Lean's three standard foundational axioms (`[propext, Classical.choice, Quot.sound]`).

## Repository Layout (`81` Lean 4 Files)

- `ancestor_reductions/` (`7` files) and `ancestor_proofs/` (`8` files):
  - Base zero-density deduction from large-value bounds (Ingham `3/(2 - sigma)` + Guth-Maynard `18/(5(2 - sigma))` crossover at `sigma = 7/10` yielding `30/13`), dyadic decomposition, Halasz-Montgomery dual Gram reduction, and Layers `1-4`.
- `reductions/` (`29` files) and `proofs/` (`29` files):
  - **Layers `5-10`**: Exact Gram kernel factorization, smooth compactly supported `[1/2, 5/2]` quartic weight domination (`w(u) = (16/9)(u - 1/2)^2(5/2 - u)^2`), symmetric off-diagonal folding, diagonal extraction (`C_diag = 3`), and Nyquist phase-regime splitting (`|Delta| <= (pi/2) N` vs `|Delta| > (pi/2) N`).
  - **Layers `11-16`**: Sub-Nyquist small-shift closure (`|Delta| <= 2`, `C_NS = 6`), two-level discrete Abel summation by parts ("Pincher-in-Pincher"), Jordan chord lower bound on the unit circle, exact quartic envelope discrete derivative bounds (`B_q = 4`, `D_1 q = 32`, `D_2 q = 512`), and unconditional closure of the medium-shift dispersion constant (`C_med = 1,700,000`).
  - **Layers `17-22`**: Short-time regime closure (`T <= (pi/2) N`), unit-sphere homogeneity, two-stream overlapping `[0, 4D]` time-window localization (eliminating `T/D` dilution), dyadic shift-octave decomposition, 1-separated pigeonhole packing (`|W'| <= 5D`), ultra-long/sparse horizon closure (`D >= |W'| N^(8/5)`), `ell^3` cubic operator lifting (`M = |S|^3`), and diagonal/off-diagonal trace splitting (`Tr(G^3) = |W_0| N^3 + Off(W_0)`).
  - **Layers `23-29`**: Smooth envelope embedding of the cubic trace (`E_W <= Tr(G_W^3)` with `W(k) = w((N/2 + 1 + k)/N)`), pairwise cubic shift bound (`Off(W_0) <= |W_0| sup_r sum_s |G_W(r,s)|^2`), discrete-to-continuous Euler-Maclaurin approximation (`C_cont = 104,000,000`), 1D continuous Gallagher-Sobolev inequality, Leibniz differentiation under the `[1/2, 5/2]` dual integral, continuous logarithmic-frequency Fejer-Arctan `L^2` bound (`<= 64 int ||H||^2`), and exact `L^2([1/2, 5/2])` harmonic mode orthogonality closing `C_LS = 3,500`.
  - **Layer `30`**: Hollow-triangle `(t_1, t_2, t_3)` vertex decomposition (`t_1 != t_2, t_2 != t_3, t_3 != t_1`), annihilation of 2-vertex and 3-vertex pinched collisions, and decoupled hollow-Gram pair-energy bound (`||H_gram(t_1, t_2)||^2`).
- `formal_conjectures_companions/` (`8` files):
  - `pr1/`: `DensityHypothesis.lean`, `RiemannZetaZeros.lean`
  - `pr2/`: `DirichletPolynomialLargeValues.lean`, `MontgomeryLargeValues.lean`
  - `pr3/`: `ColossallyAbundantNumber.lean`, `ColossallyAbundantSupport.lean`
  - `pr4/`: `HardyLittlewood.lean`, `SelbergSieveQuadraticForm.lean`

## Verification

1. **Inside `open-math-agents`** (`upstreamCommit = 9097e2f90e66d2f6244209cb1c07f7120d17ec53`):
   - Copy `ancestor_reductions/*.lean` and `reductions/*.lean` into `reductions/`, and `ancestor_proofs/*.lean` and `proofs/*.lean` into `proofs/`.
   - Run `python3 -I tools/lint.py <file> data/catalog.json` and `tools/check.sh <file> verdict.json`.
2. **Standalone against a built `formal-conjectures` Lake workspace**:
   - Run `python3 verify_all.py --workspace /path/to/formal-conjectures`.

## License

Apache-2.0 (matching `formal-conjectures` and `open-math-agents`).
