## Berry–Esseen constant (19). Remove the asterisk at Esseen’s bound

Could we remove the asterisk from the sharp upper bound for the i.i.d. Berry–Esseen constant?

Bartosz Kołodziejek and I have formalized a stronger statement in Lean. In the notation of [19](https://teorth.github.io/optimizationproblems/constants/19a.html), fix the sample size $n$ and maximize $\sqrt n\,\Delta_n/\beta_3$ over the admissible laws. Call this supremum $A_n$ and its restriction to standardized Bernoulli laws $B_n$. We prove

$$
A_n=B_n<c_E\quad(n\ge1),\qquad \lim_{n\to\infty} A_n=\sup_{n\ge1} A_n=c_E.
$$

Thus every individual sample size reduces to a binomial problem. Taking the supremum over $n$ gives Zolotarev’s conjecture in the normalization of the page.

We are preparing a new Lean formalization and a new manuscript for arXiv. For now, we give a short sketch of the proof checked in the run linked below.

[One-page statement and bounds for n = 1–30](https://github.com/rodziewiczk/berry-esseen-c19/blob/main/sharp-result.pdf) · [Five-page proof sketch](https://github.com/rodziewiczk/berry-esseen-c19/blob/main/proof-sketch.pdf)

[Full Lean source](https://github.com/rodziewiczk/zolotarev-palomar/tree/449be8ab63350f463e8dd586dd1cc94b0fc54c35) · [Formal statement](https://github.com/rodziewiczk/zolotarev-palomar/blob/449be8ab63350f463e8dd586dd1cc94b0fc54c35/Challenge.lean#L23-L91) · [Proof](https://github.com/rodziewiczk/zolotarev-palomar/blob/449be8ab63350f463e8dd586dd1cc94b0fc54c35/Solution.lean) · [Full Palomar verification](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49125707976/job/151116935598)

Palomar’s automated verification passed for `SharpIID.zolotarev` at commit `449be8ab` (submission `pgidu3rv4ylr`). We have requested registration and will add the permanent entry link as soon as it appears. In the meantime, would you be willing to sign off on the change on the strength of the formalization and the public run?

The numerical table and the asymptotic expansion on the one-page sheet are separate from the Lean statement. This updates the evidence for the sharp bound without changing the historical entries for earlier bounds. I found no open PR touching `constants/19a.md` when preparing the change on 13 December 2026.

We used OpenAI Codex extensively in developing the proof, producing Lean code and preparing this submission.
