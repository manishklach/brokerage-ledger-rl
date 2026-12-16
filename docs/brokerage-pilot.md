# How we can help a brokerage

[Overview](../README.md) · [Technical integration](integration.md) · [Model choices](open-models.md) · [Roadmap](roadmap.md)

**Start with one question your support team keeps escalating.** For example,
“Why does my trade confirmation show 150 in proceeds when my gain is only 50?”
We can build a read-only review that shows the opening cost, closing cash,
dates and source rows behind that difference. When the opening record is
missing, the reviewer sees what to request next.

## What changes after the first investigation

Consider a support desk that receives several tickets about gains after
partial assignments. An analyst finds that the export omitted one settlement
event. That discovery can change how the brokerage handles the next ticket.

1. **Operations** checks which other closes rely on the missing event and
   requests corrected records. Affected cases stay open.
2. **Engineering** turns the discrepancy into two fictional fixtures, one
   with the settlement and one without it. Every reader update must preserve
   the correct inventory and identify incomplete evidence.
3. **The model team** tests whether a proposed assistant cites the right
   fills and asks for evidence when it is missing. A model upgrade must
   pass the same checks before it reaches the desk.

This is a proposed workflow. Detecting an omitted event requires an
independent control, such as a position statement or a settlement feed.
The ledger cannot infer every omission from an internally consistent file.

### Make the business case with desk data

For a pilot, count eligible tickets per month and measure average analyst
minutes per ticket before and during parallel review. Include investigation,
verification, escalations and rework. Multiply the difference in minutes by
monthly ticket volume and divide by 60 to estimate staff hours released.

For example, **1,200 tickets × 5 minutes saved ÷ 60 = 100 hours per month**.
These figures are illustrative. Report additional infrastructure and
maintenance costs separately. Count time savings only if independent review
finds that accuracy and escalation quality meet the agreed thresholds.

## Choose the first workflow

| Team | Question we can investigate | What we would deliver |
| --- | --- | --- |
| Brokerage operations | Which option closes cannot be matched to inventory? | A daily list of affected contracts, missing quantities, source rows and reasons for review. |
| Client support and partner desks | Why does a close appear in a different reporting period? | An agent-facing explanation with effective and posted dates, a link back to the source and a suggested next step. |
| Reporting and finance | Where do our realized lots disagree with a reconstruction? | A comparison by period and contract, with broker-reported amounts kept separate from provisional FIFO results. |
| Product and ML | Which client questions can a model answer reliably? | A private test set, a baseline without training and a decision on whether a tuned model is worth deploying. |

The repository provides the calculation and evaluation code. The desk views,
ticket links, access controls and delivery into your systems are integration
work. We would start with staff review before considering client-facing use.

## A case an analyst can check

A fictional account bought two contracts for 200 in total. One closed for 150
on December 31 and posted January 2. Both cash amounts already include fees.

| Evidence | What the analyst can say | What to check next |
| --- | --- | --- |
| Opening row 3 and closing row 2 | One contract used 100 of opening cost. Provisional gain is 50. Effective reporting puts it in December. | Compare the broker's assigned lot and reported gain. One contract remains from this opening. |
| Closing row 2 alone | The file shows 150 of proceeds. Cost and gain are unknown. | Retrieve prior inventory or the earlier opening fill. Keep the case open. |

[Run both cases locally](integration.md#run-the-example). A different broker
lot election can legitimately produce a different gain. The desk needs the
broker's allocation before it can explain a discrepancy as an error.

## How a case moves through review

```mermaid
flowchart TD
    A[Broker exports] --> B[Map events and preserve source rows]
    B --> C[Reconcile quantities, dates and cash]
    C --> D{Enough evidence?}
    D -->|Yes| E[Compare provisional and reported lots]
    D -->|No| F[Flag missing records for the desk]
    E --> G[Analyst review]
    F --> G
    G --> H[Regression tests]
    G -. Approved patterns only .-> I[Synthetic model training and evaluation]
```

## What makes this reusable

One investigation can produce three things. An analyst gets a traceable
calculation. An engineer gets a regression case that detects a future change
in allocation. With permission, an ML team can turn the **pattern** into
synthetic examples where the correct status and evidence are machine-checkable.
One useful variation removes the opening row. A model that still reports a gain
has failed a test that a fluent explanation might otherwise pass.

The reusable engineering is in the [lot matcher](../option_lots.py),
[evidence checks](../ledger_evidence.py), [scorers](../rewards.py) and
[evaluation method](evals.md). A partner engagement adds its event mappings,
review decisions and private tests. The public code is [Apache-2.0](../LICENSE).
We would agree separately on data use, retention, ownership of custom work and
adapter distribution before training. A brokerage can adopt the ledger alone.

## How we would run a pilot

1. **Scope together.** Pick one account type, one instrument family and one
   month. Bring an operations owner, a data engineer and a reviewer who can
   resolve disputed lots. Agree which statement is authoritative for each field.
2. **Map and reconcile.** We build a reader from a de-identified sample,
   include earlier inventory, check dates and fee conventions, and return a
   list of matched, unresolved and excluded records with explanations.
3. **Review exceptions.** Your team checks a sample of matches and each new
   exception type. We correct mapping errors, document policy differences
   and keep unresolved evidence visible. Reserve a later period for testing.
4. **Compare in parallel.** Staff work equivalent cases with the existing
   process and the proposed report. We deliver a scorecard, a review guide
   and a recommendation to expand, revise or stop.

### Decide what success means before starting

| Measure | How we would measure it |
| --- | --- |
| Coverage | Matched eligible closes / all eligible closes. Show rejected and excluded rows separately with reasons. |
| Agreement | Count and sum absolute differences against independently checked broker amounts for comparable lots. Keep unmatched lots visible. |
| Safety | Count cases incorrectly confirmed / reviewed cases without sufficient evidence. Show the denominator and individually review every false confirmation. |
| Desk impact | Compare median handling time and escalation rate on comparable ticket types. Include time spent checking the output. |
| Model value | Compare the same cases with lookup alone, a stock model and any tuned model. Include timeouts, cost per resolved case and reviewer corrections. |

A proposed release condition is zero unexplained differences in agreed control
totals and zero false confirmations on the reviewed safety set. A small clean
sample still needs monitoring. These are proposed pilot criteria, not customer results.

**To scope a pilot**, share the workflow, example column names, a fictional
case and the expected resolution. Use a private channel for anything derived
from clients. Never attach statements, credentials or identifiers to public issues.
