# Integrate a brokerage export

[Plan a pilot](brokerage-pilot.md) · [Field contracts](workflow.md#broker-integrations) · [Model evaluation](open-models.md)

Begin with a batch export for one account and one currency. The existing CSV
readers expect one broker's layout. For a different layout, write a reader
that produces Python records. Renaming the headers alone cannot establish
settlement direction, contract identity or how fees affect cash.

## Run the example

From the repository root with Python 3.11 or newer, run this synthetic
example. It needs no account, server, GPU or network connection.

```bash
python -m docs.broker_demo
```

Expected output from [the example reader](broker_demo.py) and the actual
option matcher:

```text
Complete | close 2 | open 3 | provisional_fifo | P&L 50.00
Missing opening | close 2 | insufficient_open_quantity | unmatched 1 | P&L unknown
```

The fictional feed uses BTO and STC. The reader maps them to ledger actions,
keeps the original row numbers and passes signed total cash as decimals.
Try changing the sale from 150 to 150.01 in a scratch copy. The first
answer should move by a cent. The second must still be unknown.

## Map the feed

| Ask the broker for | What we would implement | Acceptance example |
| --- | --- | --- |
| Account, currency, venue, instrument ID and contract master | Partition before matching. Keep raw IDs in a private crosswalk to source file and line. | Two accounts with identical contracts cannot supply inventory for each other. Reject ambiguous contract keys. |
| Execution ID, lifecycle code, event time and correction links | Map side, open/close and settlement actions explicitly. Validate event order. | Two genuine partial fills survive import. A replay of the same execution is flagged for review. |
| Quantity units, multiplier, gross cash, fees and net proceeds | Normalize contracts and signed net cash once using decimal arithmetic. | Two contracts costing 200 net allocate 100 to a one-contract close. Fees already included stay included once. |
| Trade, posting and settlement dates with timezone | Preserve posted and effective dates separately. Keep settlement dates in the crosswalk. | A December 31 trade posted January 2 appears in December on effective basis and January on posted basis. |
| Opening inventory, realized lots and dated positions | Supply prior fills where available. Reconcile to independent lot and position statements. | Opening balance plus activity equals ending inventory, or there is a named exception. |

These are adapter acceptance checks. The core transaction record has no
account, currency or execution ID. It cannot detect a replay by itself.
The matcher sorts by effective date, then descending source line for same-day
events. Verify that convention against the feed before using it. If it fails,
implement explicit sequencing with a source crosswalk or quarantine the case.
Do not invent an opening trade from a balance without a documented basis.

## Connect the reader

1. Validate headers and schema version before processing rows. Record file
   hash, row counts and mapping version. Preserve rejected rows and reasons
   privately. Fail closed if a new layout changes column meaning.
2. Produce [Transaction](../ledger.py) objects. Use the same option key across
   inputs, for example `DEMO 2026-02-20 100 C`. Check that every expected
   option is recognized. The matcher skips symbols outside its option pattern.
3. Call [match_options](../option_lots.py) for provisional allocations.
   Inspect `closes`, `unresolved_contracts` and quarantined event references.
   Check inventory shortfalls even when some fills matched.
4. For annual review use [review_lots](../period_review.py). For a portfolio
   report use [build_portfolio_report](../portfolio_review.py) with normalized
   lots and dated holdings. Follow the [record definitions](workflow.md#broker-integrations).
   A single holdings snapshot cannot establish historical unrealized P&L.
5. Return the evidence to an authorized reviewer. Include account scope,
   source references, date basis, snapshot date, allocation assumption,
   broker amount, provisional amount, difference and reason for escalation.

The example covers two trade codes only. Extending the installed
`ledger-review` CLI to select another reader requires wiring that reader
into [ledger_review.py](../ledger_review.py). A direct Python call does not
inherit the CLI's audit hashes, write protections or exit codes.

## Before a live feed

Run corrections, partial assignments, expiries, symbol changes, mixed accounts
and missing history through the reader. Compare quantity and cash independently.
For new markets, validate contract multipliers, rounding precision, charges,
settlement and reporting rules with the broker. The current matcher allocates
to cents. Keep unsupported products out of scope until fixtures pass.

Use an isolated, read-only copy with restricted output access. Keep raw data,
crosswalks, prompts and scorecards out of Git. Agree retention and deletion
before processing. Start in parallel with the current desk and retain its
existing review path if the import, reconciliation or model fails.
