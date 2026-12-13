# Two-point optimality in the i.i.d. Berry–Esseen inequality

**Bartosz Kołodziejek and Kacper Rodziewicz**

[One-page statement and bounds for the first thirty sample sizes](sharp-result.pdf) · [Five-page proof sketch](proof-sketch.pdf)

For a centered law of variance one and finite third absolute moment $\rho$, let $\Delta_n$ be the Kolmogorov distance from the standard normal law of the sum of $n$ independent copies divided by $\sqrt n$. Let $C_n$ be the supremum of $\sqrt n\,\Delta_n/\rho$ over these laws, and $C_Q(n)$ its restriction to two-point laws. Then

$$
C_n=C_Q(n)<C_E=\frac{3+\sqrt{10}}{6\sqrt{2\pi}}\quad(n\ge 1),\qquad
\lim_{n\to\infty} C_n=\sup_{n\ge1}C_n=C_E.
$$

The supremum over all sample sizes is the [Berry–Esseen constant, problem 19](https://teorth.github.io/optimizationproblems/constants/19a.html). For each fixed sample size the first equality reduces the optimization over laws to a finite family of one-dimensional binomial problems.

## Lean 4

[Full source at the verified commit](https://github.com/rodziewiczk/zolotarev-palomar/tree/449be8ab63350f463e8dd586dd1cc94b0fc54c35) · [Definitions and statement](https://github.com/rodziewiczk/zolotarev-palomar/blob/449be8ab63350f463e8dd586dd1cc94b0fc54c35/Challenge.lean#L23-L91) · [Proof](https://github.com/rodziewiczk/zolotarev-palomar/blob/449be8ab63350f463e8dd586dd1cc94b0fc54c35/Solution.lean) · [Palomar verification run](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49125707976/job/151116935598)

The sketch follows the proof of `SharpIID.zolotarev` at this commit. We are preparing a new Lean formalization and a new manuscript for arXiv.

## Supplementary results

The [numerical enclosures](values/) and the [second-order expansion, Theorem 9.1 and Corollary 9.3](https://hexagonmath.org/2610.00147v3) on the one-page sheet are separate from the formalized theorem.

The [TeX sources](src/) can be compiled with Tectonic. In that directory, run `python values.py` with ReportLab installed, then `tectonic --outdir .. sharp-result.tex` and `tectonic --outdir .. proof-sketch.tex`.

OpenAI Codex was used extensively in the proof development, the Lean formalization and the preparation of these notes.
