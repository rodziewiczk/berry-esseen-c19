"""Verify the n=1,...,30 table by global enclosure, using python-flint 0.9.0."""
from csv import DictReader
from math import comb
from pathlib import Path
from flint import arb, ctx

ctx.prec = 160
sqrt2 = arb(2).sqrt()
sqrt2pi = (2 * arb.pi()).sqrt()


def discrepancy(n, k, p):
    q = 1 - p
    v = n * p * q
    a = v.sqrt()
    z = (k - n*p) / a
    # Positive discrepancy at the right side of the jump.
    cdf = sum(comb(n, j) * p**j * q**(n-j) for j in range(k+1))
    return cdf - (-z/sqrt2).erfc()/2


def weight(n, p):
    return (n*p*(1-p)).sqrt() / (p*p + (1-p)**2)


def covered(n, k, left, right, cap):
    """Prove W D < cap on this closed interval. False means subdivide."""
    p = left.union(right)
    q = 1-p
    v = n*p*q
    if not v > 0:
        return False
    a = v.sqrt()
    b = p*p + q*q
    if not b > 0:
        return False
    w = a/b
    if w < cap:
        return True
    c = (left+right)/2
    dc = discrepancy(n, k, c)
    # D' = F' - phi(z) z', with -z' = n/(2a^3) [k q + (n-k) p].
    z = (k-n*p)/a
    phi = (-(z*z)/2).exp()/sqrt2pi
    df = -(n-k)*comb(n,k)*p**k*q**(n-k-1) if k < n else arb(0)
    dd = df + phi*n*(k*q+(n-k)*p)/(2*a*v)
    d = dc + (p-c)*dd
    if w*d < cap:
        return True
    # Second use of the mean value theorem preserves cancellation at a maximum.
    dw = w*(q-p)*(n/(2*v) + 2/b)
    return weight(n,c)*dc + (p-c)*(dw*d + w*dd) < cap


def verify(n, jump, numerator, encoded):
    if not (1 <= n <= 30 and 0 <= jump <= n and 0 < numerator < 2**36):
        raise ValueError("Invalid witness")
    if len(encoded) != 12 or not encoded.startswith("0.") or not encoded[2:].isdigit():
        raise ValueError("Expected ten places")
    units = int(encoded[2:])
    lower = arb(2*units-1)/(2*10**10)
    upper = arb(2*units+1)/(2*10**10)
    u = units // 100000 + 1
    if not (arb(u-1)/100000 < lower and upper < arb(u)/100000):
        raise ArithmeticError("Five-place enclosure")
    seed = arb(numerator)/2**36
    if not weight(n,seed)*discrepancy(n,jump,seed) > lower:
        raise ArithmeticError(("lower",n,jump))
    # For p or q <= eps, D <= 1, W <= sqrt(n eps)/(1-2 eps).
    eps = arb(1)/2048
    if not (n*eps).sqrt()/(1-2*eps) < lower:
        raise ArithmeticError("endpoint")
    count = 0
    for k in range(n+1):
        cap = upper if k == jump else lower
        stack = [(eps, 1-eps, 0)]
        while stack:
            left, right, depth = stack.pop()
            if covered(n,k,left,right,cap):
                count += 1
                continue
            if depth >= 52:
                raise ArithmeticError(("unresolved",n,k,left,right))
            mid = (left+right)/2
            stack.extend([(left,mid,depth+1),(mid,right,depth+1)])
    return count


if __name__ == "__main__":
    with Path(__file__).with_name("claims.csv").open(encoding="ascii") as f:
        rows = list(DictReader(f))
    if [int(r['n']) for r in rows] != list(range(1,31)):
        raise ValueError("Incomplete table")
    print("n,k,rounded_C,verified_intervals")
    for row in rows:
        n, k = int(row['n']), int(row['k'])
        value = row['rounded_C']
        leaves = verify(n,k,int(row['p_numerator']),value)
        print(n,k,value,leaves,sep=",",flush=True)

