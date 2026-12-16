# Evaluate and post-train an open-weight model

[Brokerage pilot](brokerage-pilot.md) · [Training recipes](training.md) · [Evaluation protocols](evals.md) · [Results](../README.md#benchmarks)

**A brokerage can change models and keep the evidence checks.** We can start
with a model the brokerage already approves. First test whether it interprets
a request or cites the right records. Only train when a repeatable failure
remains after fixing the data, prompt, retrieval and decoding settings.

## Choose the smallest useful experiment

| Path | Available today | Work for a new model |
| --- | --- | --- |
| Ledger only | Local matching, reconciliation and evidence checks | None. Establish the operational baseline here. |
| Stock inference | [Server evaluator](../evaluate_portfolio_server.py) accepts a model ID and compatible chat endpoint. The private query Site used stock Inkling 2 Mini. | Check the server API, output schema, prompt format and token budget. Changing the evaluator does not reconfigure the Site. |
| Supervised fine-tuning (SFT) | Qwen3-8B pilot and a separate Inkling 2 Mini LoRA experiment | Adapt the tokenizer, training format, model loader, trainable layers and checkpoint recovery. |
| Reinforcement learning (RL) | [Qwen pilot](../train_pilot.py) uses group relative policy optimization (GRPO) with executable rewards. | Connect generated completions to the scorer in a compatible trainer. Inkling GRPO and other model families remain unverified here. |

Another open-weight instruction model can be a candidate. Check its license,
commercial terms, data handling, hardware and serving support before choosing
it. The code license does not grant rights to model weights. Train a fresh
adapter for each compatible base revision. The reusable pieces are the case
definitions, split policy, reference answers, rewards and tests.

## Candidate for evaluation — NVIDIA Nemotron

[NVIDIA Nemotron](https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/)
is on the roadmap. We have no integration, training run or benchmark result
for this family. We would select one instruction checkpoint after checking
its model card, license, memory requirements and serving support.

First test whether it can distinguish a missing opening fill from a valid
partial allocation and cite integer row IDs. Check the tokenizer and
completion format on synthetic examples before running a comparison.
A successful API call establishes connectivity only. Compare exact answers,
false confirmations, latency and cost with Inkling and Qwen on the same
cases. Advance to adapter training only for persistent, measurable failures.
See the [GPU experiment plan](roadmap.md#gpu-partnership).

## 1. Run a synthetic baseline

From the checkout, use Python 3.11+, curl and an approved server exposing
`/v1/models` and `/v1/chat/completions`. Set `PORTFOLIO_BENCHMARK_API_KEY`
through your environment's secret manager. Replace the URL and model ID.
The command sends synthetic evidence prompts, uses four concurrent workers
and can incur inference charges.

```bash
python evaluate_portfolio_server.py --base-url https://YOUR_SERVER/v1 --model YOUR_MODEL_ID --expanded-evidence --max-tokens 512 --output artifacts/candidate-stock.json
```

Repeat with the tuned model under a distinct output filename. Match prompts,
cases, scorer, temperature, effort where supported and completion cap. Record
model revisions, runtime, GPU, latency and spend separately. Inspect
`failed_requests` and `truncated` before interpreting any score. A reply cut
off before its citations may call for a decoding change.

## 2. Turn a reviewed failure into training data

Suppose a close requires three contracts on a specific opening date. The
ledger finds only two on that date and a third on the wrong day. Keep the
date constraint. Generate variants with exactly enough inventory, a shortfall
and several possible allocations. Require an analyst to review the rule and
a sample against independently verified records.

- For the [hard lot task](../lot_pilot_data.py), use its own status vocabulary
  and integer source lines. Do not mix its labels with the richer broker
  evidence statuses without an explicit mapping.
- Reserve unseen instruments, dates and question phrasings for evaluation.
  Keep a separate validation set for checkpoint selection. Never turn a
  frozen test row into a training prompt. Generate independent variants.
- Use synthetic inputs first. Training prompts and endpoint evaluation can
  disclose whatever appears in them. Approve every private data path separately.

## 3. Compare SFT and RL

SFT teaches the expected response from examples. LoRA updates a small set
of adapter parameters. GRPO samples several replies and uses a reward to
favor better ones. In this pilot, the hard-lot scorer rewards an exact
answer with +1, penalizes a supported claim on missing evidence with −0.5
and gives other misses zero. The [spread scorer](../rewards.py) checks
the cited legs and signed cash. A new base model can use those same tests.

For the existing Qwen recipe only, on a prepared CUDA Linux environment:

```bash
python -m pip install -r requirements-pilot.txt
python train_pilot.py --task hard-lot --sft-steps 12 --rl-steps 0 --output artifacts/qwen-sft-only
```

Use a fresh output directory and positive `--rl-steps` to run the full
stock → SFT → GRPO sequence. That starts a new pilot. The script hardcodes
Qwen3-8B, a chat-template option, 4-bit loading and short completions. It
does not select the best validation checkpoint. For Inkling use the
[separate training and recovery notes](training.md). For a third model,
test tokenization, one optimizer step, adapter reload and generation before
committing to a full run.

## 4. Decide whether to deploy

Compare generated answers on the same untouched cases. Report exact status
plus citations, recall by status, false supports divided by all expected
unsupported cases, and failures. Check supported recall as well. A model
that rejects everything can have zero false supports. Measure the full
workflow separately, including lookup, latency, cost and analyst overrides.

Keep the simpler path if tuning adds no reliable benefit. A lower loss on
known answers alone cannot justify deployment. The ledger retains authority
over amounts and unresolved evidence at every stage.
