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

## GPU partnership

**We are seeking scheduled access to a single high-memory NVIDIA GPU or
equivalent compute credits for an initial evaluation.** An H100-class
machine is a candidate for planning. We would confirm compatibility with
the chosen runtime before booking a longer session. A brokerage partner
can contribute de-identified acceptance cases separately. Compute providers
can support synthetic experiments without receiving client data.

### What the first allocation would fund

| Stage | GPU work | Decision and public deliverable |
| --- | --- | --- |
| 1. Verify the runtime | Load stock Inkling and the saved adapter. Generate answers for a small synthetic batch with each, then restart and resume. | Record model revisions, startup and compilation time, peak memory and throughput. Stop if either variant fails or cannot resume. Publish the failure details if blocked. |
| 2. Finish the paired test | Run both variants on the same frozen broker cases in an approved environment. Save outputs incrementally using identical prompts and decoding settings. | Publish matched coverage, per-model exact scores, recall by status, false confirmations over expected unsupported cases, truncations and cost. Report missing pairs explicitly. |
| 3. Evaluate NVIDIA Nemotron | Select a checkpoint and compare stock Nemotron, Inkling and Qwen on the same synthetic cases with a common completion budget. | Publish a reproducible comparison including hardware, runtime, latency and cost per correct answer. Mark incompatible settings and keep separately optimized runs distinct. |
| 4. Test whether training pays off | For a persistent failure pattern, compare stock, supervised LoRA and LoRA plus GRPO where supported. Choose checkpoints on separate validation data. | Publish results on a fresh test split. Retain the simpler option unless the gain survives independent review without increased false confirmations. |

Nemotron is a proposed candidate. No Nemotron experiment has run.
The existing Inkling checkpoint improved the likelihood of known answers.
The outstanding test is whether it generates better answers on its own.
See the [benchmark record](../README.md#benchmarks) for the incomplete run.

### Budget and reporting

- Start with one short, capped compatibility session. Agree a cash or
  GPU-hour ceiling and a shutdown deadline before provisioning. Include
  startup, compilation, retries and storage in the estimate.
- Use observed time per batch and the number of batches remaining to
  estimate the next allocation. Stop on repeated startup failure or a
  projected overrun. Shut down compute after each session.
- Keep private prompts, replies and adapters in the approved environment.
  Publish synthetic reproduction steps, aggregate metrics, run settings
  and limitations. Report negative results and failed runs too.
- Continue the second broker reader and staff pilot independently of GPU
  availability. Model experiments must earn their place in the workflow.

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
