# retry-backoff-policy

Created and owned by Shoukhin.

Deterministic bounded retry policy with optional full or equal jitter and Retry-After guidance.

## Usage (Python 3.10+)

```sh
python tool.py 3 --base 1 --cap 60 --mode equal --fraction 0.5
python -m unittest -v
```

Attempt 1 is the first retry after the initial failure. Exponential delay doubles each retry until the cap. Jitter uses a caller-provided fraction in [0,1], so tests are deterministic; callers should obtain independent random fractions for actual workers. Retry-After is a nonnegative delay in seconds and takes precedence over the local cap; the result indicates this explicitly. This utility calculates delays only and does not retry or execute commands.

## License
MIT. See LICENSE.
