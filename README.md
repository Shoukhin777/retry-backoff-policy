# retry-backoff-policy

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Calculate capped exponential retry delays with deterministic jitter and optional Retry-After guidance.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Retry attempt, base, cap, jitter mode, fraction and optional Retry-After |
| Output | Calculated delay |
| Limits | Calculates delays only; does not retry operations or execute commands. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py 3 --base 1 --cap 60 --mode equal --fraction 0.5
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Backoff #FaultTolerance #Python #Resilience #Retry #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Deterministic bounded retry policy with optional full or equal jitter and Retry-After guidance.

## Usage (Python 3.10+)

```sh
python tool.py 3 --base 1 --cap 60 --mode equal --fraction 0.5
python -m unittest -v
```

Attempt 1 is the first retry after the initial failure. Exponential delay doubles each retry until the cap. Jitter uses a caller-provided fraction in [0,1], so tests are deterministic; callers should obtain independent random fractions for actual workers. Retry-After is a nonnegative delay in seconds and takes precedence over the local cap; the result indicates this explicitly. This utility calculates delays only and does not retry or execute commands.

## License
MIT. See LICENSE.
