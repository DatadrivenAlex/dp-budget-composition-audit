# Dp Budget Composition Audit

Offline basic differential-privacy budget composition and release-plan validation with exact decimal arithmetic.

## What it demonstrates

Exact Decimal arithmetic, repeated releases, per-step cumulative spend, inclusive epsilon/delta ceilings, explicit validation.

## How it works

For sequential releases the basic composition bound adds epsilon and delta separately, including repetition counts. Caps are inclusive and each cumulative row shows whether it remains under both limits. Over-budget plans are reported rather than blocked or executed. Decimal values are limited to 30 digits and exponents from -30 to 30; each count is at most 1,000,000 and each plan at most 100,000 entries.

## Run

Requires Python 3.11 or later; no third-party dependencies. From the repository root:

```sh
python privacy_budget.py examples/plan.json
python -m unittest discover -s tests -v
```

The JSON input in `examples/` is deliberately small and synthetic. The module can also be imported in other Python code.

## Scope and limitations

Basic sequential composition is a conservative upper bound, not advanced composition, RDP, subsampling amplification or parallel composition. Assumes each supplied release genuinely satisfies its stated DP guarantee on the same population; this tool does not validate mechanisms, accounting scope or data handling, add noise, perform releases, or establish compliance.

This is an educational demonstration, not a production deployment.
