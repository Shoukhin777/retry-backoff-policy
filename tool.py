# Created and owned by Shoukhin.
"""Calculate bounded retry delays with explicit jitter semantics."""
import argparse
import json
import math

def finite(value, name):
    if type(value) not in (int, float):
        raise ValueError(name + " must be numeric")
    try:
        n = float(value)
    except OverflowError:
        raise ValueError(name + " must be finite") from None
    if not math.isfinite(n) or n < 0:
        raise ValueError(name + " must be finite and nonnegative")
    return n

def delay(attempt, base, cap, mode="none", fraction=0.0, retry_after=None):
    if type(attempt) is not int or attempt < 1:
        raise ValueError("attempt must be a positive integer")
    base, cap = finite(base,"base"), finite(cap,"cap")
    fraction = finite(fraction,"fraction")
    if not 0 < base <= cap or fraction > 1 or mode not in ("none","full","equal"):
        raise ValueError("invalid policy parameters")
    # Determine saturation using logarithms before evaluating the exponential.
    exponent = attempt - 1
    if exponent >= math.ceil(math.log2(cap) - math.log2(base)):
        bounded = cap
    else:
        try:
            bounded = min(cap, math.ldexp(base, exponent))
        except OverflowError:
            bounded = cap
    local = bounded
    if mode == "full":
        local = bounded * fraction
    elif mode == "equal":
        local = bounded / 2 + bounded / 2 * fraction
    result = local
    if retry_after is not None:
        result = max(local, finite(retry_after,"retry_after"))
    return {"attempt":attempt,"bounded_seconds":bounded,
            "local_seconds":local,"delay_seconds":result,
            "retry_after_exceeds_cap":result > cap}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("attempt",type=int)
    p.add_argument("--base",type=float,default=1)
    p.add_argument("--cap",type=float,default=60)
    p.add_argument("--mode",choices=["none","full","equal"],default="none")
    p.add_argument("--fraction",type=float,default=0)
    p.add_argument("--retry-after",type=float)
    a=p.parse_args()
    try:
        print(json.dumps(delay(a.attempt,a.base,a.cap,a.mode,a.fraction,a.retry_after),allow_nan=False))
    except ValueError as exc:
        p.error(str(exc))
if __name__=="__main__":
    main()
