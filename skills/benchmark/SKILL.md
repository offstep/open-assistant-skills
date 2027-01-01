---

name: benchmark
version: 1.0.0
description: Measure performance baselines and detect regressions across browser Core Web Vitals (LCP, INP, CLS, page weight), API endpoint latency percentiles, and build/test feedback times, with before/after comparison stored in git-tracked .ecc/benchmarks JSON. Use when checking page speed, responding to 'it feels slow' reports, verifying launch performance targets, or comparing stack alternatives.
license: MIT
metadata:
  origin: ECC
---

# Benchmark — Performance Baseline & Regression Detection

## When to Use

- Before and after a PR to measure performance impact
- Setting up performance baselines for a project
- When users report "it feels slow"
- Before a launch — ensure you meet performance targets
- Comparing your stack against alternatives

## How It Works

### Mode 1: Page Performance

Measures real browser metrics via browser MCP:

```
1. Navigate to each target URL
2. Measure Core Web Vitals:
   - LCP (Largest Contentful Paint) — target < 2.5s
   - CLS (Cumulative Layout Shift) — target < 0.1
   - INP (Interaction to Next Paint) — target < 200ms
   - FCP (First Contentful Paint) — target < 1.8s
   - TTFB (Time to First Byte) — target < 800ms
3. Measure resource sizes:
   - Total page weight (project-specific budget; do not treat 1MB as universal)
   - JS bundle size (project-specific budget; do not treat 200KB gzipped as universal)
   - CSS size
   - Image weight
   - Third-party script weight
4. Count network requests
5. Check for render-blocking resources
```

### Mode 2: API Performance

Benchmarks API endpoints:

```
1. Warm up, then run a representative number of requests agreed for the environment; 100 is only a smoke-test example
2. Measure: p50, p95, p99 latency
3. Track: response size, status codes
4. Use a staged load profile with approved concurrency/rate ceilings; 10 concurrent requests is only an example, not a production load target
5. Compare against SLA targets
```

### Mode 3: Build Performance

Measures development feedback loop:

```
1. Cold build time
2. Hot reload time (HMR)
3. Test suite duration
4. TypeScript check time
5. Lint time
6. Docker build time
```

### Mode 4: Before/After Comparison

Run before and after a change to measure impact:

```
/benchmark baseline    # saves current metrics
# ... make changes ...
/benchmark compare     # compares against baseline
```

Output:
```
| Metric | Before | After | Delta | Verdict |
|--------|--------|-------|-------|---------|
| LCP | 1.2s | 1.4s | +200ms | WARNING: WARN |
| Bundle | 180KB | 175KB | -5KB | ✓ BETTER |
| Build | 12s | 14s | +2s | WARNING: WARN |
```

## Output

Stores baselines in `.ecc/benchmarks/` as JSON. Git-tracked so the team shares baselines.

## Integration

- CI: run `/benchmark compare` on every PR
- Pair with `/canary-watch` for post-deploy monitoring
- Pair with `/browser-qa` for full pre-ship checklist

## Measurement safety and interpretation

- Core Web Vitals thresholds are field-performance targets (LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at the 75th percentile), not guarantees for every synthetic run. Record device, network, geography, browser, sample size, and field-vs-lab source.
- Page-weight, bundle-size, FCP, TTFB, API p95/p99, concurrency, and build-time values in this skill are project-specific example budgets, not universal pass/fail standards. Agree targets from the product's constraints and user outcomes.
- Do not run load tests against production or third-party endpoints without explicit authorization, a safe rate/concurrency ceiling, and a rollback/stop plan. Prefer staging and synthetic data; protect shared services from load-test impact.
- Warm up, repeat runs, report distributions and failures, control cache state, and compare equivalent builds/environments. One run or CPU submission time is not a reliable performance claim.
- Before committing `.ecc/benchmarks` baselines, remove credentials, raw URLs with tokens, personal data, customer IDs, and commercially sensitive traffic details. Obtain approval before adding tracked benchmark artifacts.
