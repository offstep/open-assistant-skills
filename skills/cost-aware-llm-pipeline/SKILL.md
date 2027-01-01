---

name: cost-aware-llm-pipeline
version: 1.0.0
description: Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. Use when LLM spend needs to come down, or when routing tasks across model tiers and budgets.
metadata:
  origin: ECC
---

# Cost-Aware LLM Pipeline

Patterns for controlling LLM API costs while maintaining quality. Combines model routing, budget tracking, retry logic, and prompt caching into a composable pipeline.

## When to Activate

- Building applications that call LLM APIs (Claude, GPT, etc.)
- Processing batches of items with varying complexity
- Need to stay within a budget for API spend
- Optimizing cost without sacrificing quality on complex tasks

## Core Concepts

### 1. Model Routing by Task Complexity

Automatically select cheaper models for simple tasks, reserving expensive models for complex ones.

```python
MODEL_OPUS = "claude-opus-5-6"
MODEL_SONNET = "claude-sonnet-5-6"
MODEL_HAIKU = "claude-haiku-5-5"
ALLOWED_MODELS = {MODEL_OPUS, MODEL_SONNET, MODEL_HAIKU}

_SONNET_TEXT_THRESHOLD = 10_000  # illustrative only; calibrate with task evals
_SONNET_ITEM_THRESHOLD = 30     # illustrative only; item count is not a quality metric

def select_model(
    text_length: int,
    item_count: int,
    force_model: str | None = None,
) -> str:
    """Illustrative heuristic only; validate routing against representative quality/cost evals."""
    if force_model is not None:
        if force_model not in ALLOWED_MODELS:
            raise ValueError("Model is not in the configured allowlist")
        return force_model
    if text_length >= _SONNET_TEXT_THRESHOLD or item_count >= _SONNET_ITEM_THRESHOLD:
        return MODEL_SONNET  # Complex task
    return MODEL_HAIKU  # Simple task (3-4x cheaper)
```

### 2. Immutable Cost Tracking

Track cumulative spend with frozen dataclasses. Each API call returns a new tracker — never mutates state.

```python
from dataclasses import dataclass

# Integer micro-dollars avoid binary floating-point accumulation errors.
@dataclass(frozen=True, slots=True)
class CostRecord:
    model: str
    input_tokens: int
    output_tokens: int
    cost_micro_usd: int

@dataclass(frozen=True, slots=True)
class CostTracker:
    budget_limit_micro_usd: int = 1_000_000  # illustrative $1.00 limit
    records: tuple[CostRecord, ...] = ()

    def add(self, record: CostRecord) -> "CostTracker":
        """Return new tracker with added record (never mutates self)."""
        return CostTracker(
            budget_limit_micro_usd=self.budget_limit_micro_usd,
            records=(*self.records, record),
        )

    @property
    def total_cost_micro_usd(self) -> int:
        return sum(r.cost_micro_usd for r in self.records)

    @property
    def over_budget(self) -> bool:
        return self.total_cost_micro_usd >= self.budget_limit_micro_usd
```

### 3. Narrow Retry Logic

Retry only on transient errors. Fail fast on authentication or bad request errors.

```python
from anthropic import (
    APIConnectionError,
    InternalServerError,
    RateLimitError,
)

_RETRYABLE_ERRORS = (APIConnectionError, RateLimitError, InternalServerError)
_MAX_RETRIES = 3

def call_with_retry(func, *, max_retries: int = _MAX_RETRIES):
    """Retry only on transient errors, fail fast on others."""
    if not isinstance(max_retries, int) or max_retries < 1:
        raise ValueError("max_retries must be a positive integer")
    if not isinstance(max_retries, int) or max_retries < 1:
        raise ValueError("max_retries must be a positive integer")
    for attempt in range(max_retries):
        try:
            return func()
        except _RETRYABLE_ERRORS as exc:
            if attempt == max_retries - 1:
                raise
            headers = getattr(getattr(exc, 'response', None), 'headers', {}) or {}
            retry_after = headers.get('retry-after')
            try:
                delay = min(30.0, max(0.0, float(retry_after))) if retry_after else min(30.0, 2 ** attempt) * random.uniform(0.5, 1.5)
            except (TypeError, ValueError):
                delay = min(30.0, 2 ** attempt) * random.uniform(0.5, 1.5)
            time.sleep(delay)  # Bounded backoff with jitter; honor Retry-After when present
    # AuthenticationError, BadRequestError etc. → raise immediately
```

### 4. Prompt Caching

Cache long system prompts to avoid resending them on every request.

```python
system = [
    {
        "type": "text",
        "text": system_prompt,
        "cache_control": {"type": "ephemeral"},  # Explicit cache breakpoint
    }
]
messages = [{"role": "user", "content": user_input}]
```

## Composition

Combine all four techniques in a single pipeline function:

```python
def process(text: str, config: Config, tracker: CostTracker, budget_store: BudgetStore, request_id: str) -> tuple[Result, CostTracker]:
    # 1. Route model
    estimated_items = estimate_item_count(text)  # Domain-specific, measured heuristic
    model = select_model(len(text), estimated_items, config.force_model)

    # 2. Check budget
    estimated_max_cost = estimate_upper_bound_micro_usd(model, text)
    reservation = budget_store.reserve_atomically(estimated_max_cost, idempotency_key=request_id)
    if reservation is None:
        raise BudgetExceededError("Budget exhausted or concurrent reservation denied")

    # 3. Call with retry + caching
    try:
        response = call_with_retry(lambda: client.messages.create(
            model=model,
            system=[{"type": "text", "text": config.system_prompt, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": text}],
        ))
    except Exception:
        # If submission status is uncertain, mark the reservation unknown and reconcile before release/retry.
        budget_store.mark_unknown(reservation)
        raise

    # 4. Track cost (immutable)
    record = CostRecord(model=model, input_tokens=..., output_tokens=..., cost_micro_usd=...)
    tracker = tracker.add(record)
    budget_store.settle(reservation, actual_cost_micro_usd=record.cost_micro_usd)

    return parse_result(response), tracker
```

## Model IDs and pricing

Do not embed a static pricing table in application logic. Model names, API IDs, context limits, output limits, cache pricing, batch discounts, and provider availability change. As of 2027-01-01, Anthropic's official model overview lists `claude-opus-5-6`, `claude-sonnet-5-6`, and `claude-haiku-5-5`; verify the current API ID and pricing at deployment time and store rates as effective-dated configuration.

Official references:
- Model IDs and capabilities: https://platform.claude.com/docs/en/models/overview
- Current pricing: https://claude.com/pricing
- Prompt caching behavior and minimum cacheable token thresholds: https://platform.claude.com/docs/en/build-with-claude/prompt-caching


## Best Practices

- **Start with the cheapest model** and only route to expensive models when complexity thresholds are met
- **Set explicit budget limits** before processing batches — fail early rather than overspend
- **Log model selection decisions** so you can tune thresholds based on real data
- **Use prompt caching** for stable system prefixes when the provider's current minimum-token and TTL rules make the cache economically useful
- **Never retry on authentication or validation errors** — only transient failures (network, rate limit, server error)

## Anti-Patterns to Avoid

- Using the most expensive model for all requests regardless of complexity
- Retrying on all errors (wastes budget on permanent failures)
- Mutating cost tracking state (makes debugging and auditing difficult)
- Hardcoding model names throughout the codebase (use constants or config)
- Ignoring prompt caching for repetitive system prompts

## When to Use

- Any application calling Claude, OpenAI, or similar LLM APIs
- Batch processing pipelines where cost adds up quickly
- Multi-model architectures that need intelligent routing
- Production systems that need budget guardrails

## Budget enforcement and operational correctness

- The immutable in-process tracker above is an audit-friendly value object, not a production budget lock. It does not coordinate concurrent workers or persist across restarts. Enforce spend with a shared atomic reservation/settlement store before dispatch so concurrent workers cannot all pass the same preflight check.
- Reserve a conservative upper bound that includes input, maximum output, thinking/reasoning where billable, tools, retries, cache writes, and provider-specific multipliers. Settle against returned usage and release unused reservation. Use integer minor units or decimal arithmetic, not binary floats.
- A per-request pre-check alone cannot prevent a request from crossing the remaining budget. Add per-task, per-session, per-day, and provider-level hard limits plus a kill switch and alerting.
- Select models from representative task evaluations with quality, refusal, latency, reliability, and cost metrics. Character count and item count are weak proxies; never silently route high-stakes or ambiguous work to a weaker model solely to save money.
- Retry only bounded transient failures. Use jitter, provider `Retry-After`, request timeouts, and an idempotency/reconciliation strategy. A network timeout after submission may still incur provider cost; do not blindly resubmit an uncertain request.
- Prompt caching requires the documented API structure and a stable prefix. Keep system instructions in the `system` field, cache only reusable content, inspect cache-read/write usage, and account for TTL and cache-write pricing.

## References consulted for this review

- Anthropic, Models overview and API IDs: https://platform.claude.com/docs/en/models/overview
- Anthropic, Pricing: https://claude.com/pricing
- Anthropic, Prompt caching: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
