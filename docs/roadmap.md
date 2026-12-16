# Brokerage roadmap

[Current evidence](../README.md#benchmarks) · [Pilot scope](brokerage-pilot.md) · [Ledger specification](../PRODUCTION_LEDGER_SPEC.md)

These are proposed milestones. Each has a decision point before further
investment. The first two can proceed without model training.

| Order | What we would build with a partner | Evidence needed to move forward |
| --- | --- | --- |
| 1. Prove a second integration | Versioned reader, event mapping, stable execution IDs and account isolation for one additional broker. | A de-identified period reconciles to independent control totals. All rejected rows, unsupported events and differences have reasons. Replays and corrections have explicit tests. |
| 2. Test the desk workflow | Staff-only case view with source references, reviewer disposition and a repeatable export. | Reviewers can reproduce each sampled calculation. Compare handling time, escalations and errors against the existing process on a later period. |
| 3. Compare models fairly | Evaluate stock models and a tuned adapter on identical cases. Complete the outstanding paired generation experiment. | Publish aggregate exact scores, status recall, false confirmations with denominators, truncations, latency and cost. Keep the ledger-only baseline. |
| 4. Train selectively | Build independent failure examples, validation-based checkpoint selection and a second trainer integration if justified. | An untouched test shows better supported answers without more false confirmations. Compare SFT alone with SFT plus RL before accepting the extra cost. |
| 5. Prepare for controlled rollout | Account authorization, tenant isolation, retention controls, monitoring, rollback and an operator runbook. | Security and operations review sign-off. Test cross-account denial, changed schemas, stale snapshots, endpoint failure and rollback to manual review. |

## What we would defer

Additional exchanges, multi-currency aggregation, jurisdiction-specific tax
logic and complex corporate actions each require their own reference data
and independent checks. We would expand one product at a time. Trade
execution and automated investment recommendations are outside this roadmap.

## How progress should be published

Keep one [benchmark table](../README.md#benchmarks) for measured results.
Label synthetic, broker-backed and operational evidence separately. Publish
only approved aggregates and fictional examples. Keep client exports,
training records and private regression hashes under the partner's controls.
