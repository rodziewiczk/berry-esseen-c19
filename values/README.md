# Interval bounds for the first thirty sample sizes

Run the checker from the repository root with Python and python-flint 0.9.0.

```sh
python -m pip install python-flint==0.9.0
python values/check.py
```

For each sample size, [claims.csv](claims.csv) specifies a jump index, a dyadic test parameter with denominator $2^{36}$ and a proposed rounded value. The checker uses Arb at 160-bit precision. It evaluates the test point to prove the lower bound. On every jump it bounds the derivative of the weighted discrepancy on dyadic intervals and applies the mean value theorem at their midpoints. A weight bound treats the two ends of the parameter range. If a comparison is inconclusive, the program subdivides or raises an error.

The upper bound for every other jump is below the lower bound for the listed jump. This certifies the maximizing index in the right-continuous convention of equation (1) of the [sketch](../proof-sketch.pdf). The program also checks that the enclosures lie strictly inside the open intervals of width $10^{-5}$ shown on the [one-page sheet](../sharp-result.pdf). These are independent numerical calculations outside the Lean formalization.
