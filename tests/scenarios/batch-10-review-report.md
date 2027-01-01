# Proposed-skill review — batch 10 (10 skills)

**Scope:** next ten `proposed` skills in registry order after batch 09. All ten reviewed; no skill is promoted to `tested` or `accepted` based on source review alone.

| Skill | Review findings and remediation |
|---|---|
| `council` | Clarified that named roles in one model context are simulated perspectives, not independent experts. Added external-data consent, cost/token bounds, dissent preservation, and separate approval for actions. |
| `council-multi-model` | Identified a stale Codex CLI pin (`0.146.0`) versus upstream latest `0.180.0` on 2027-01-01. The referenced adapter and test files are absent from this repository snapshot, so this skill cannot be called executable or independently tested here. Added explicit fail-closed/version/origin/data-sharing/cost caveats. |
| `counterparty-channel-discipline` | Clarified that YAML is a policy specification, not enforcement; sender identity must come from the trusted transport; raw group content should not be retained by default; external actions require confirmation. |
| `coupon-management` | Reworked coupon validation/redemption to use a transaction and row lock, idempotent order redemption, per-customer/global usage checks, integer minor units, currency and eligibility checks. Replaced weak random generation with `crypto.randomInt`, bounded retries, and quantity caps. Replaced retired Shopify Scripts guidance with Shopify Functions and removed legacy API/static price claims. |
| `cpp-coding-standards` | Added C++20/C++23 feature-version boundaries, non-owning view lifetime rules, ownership guidance, concurrency semantics, and input/integer safety. |
| `cpp-testing` | Added ASan/UBSan vs TSan separation, pinned dependency/container guidance, synthetic-data-only integration tests, deterministic seeds, and no unapproved production load. |
| `cross-sell-upsell-engine` | Removed unsupported AOV/CTR benchmarks and price heuristics, replaced browser URL API-key usage with server-side vendor adapter, and added privacy, fairness, compatibility, inventory, anti-dark-pattern, and randomized holdout requirements. |
| `crosspost` | Made drafting the default and required approval for exact content, destination account, platform, timing, and publication action; added rights, privacy, metadata, and current-platform-spec checks. |
| `csharp-testing` | Updated the framework guidance for current .NET 10 LTS and xUnit v3; flagged FluentAssertions v8 commercial-use licensing; clarified EF Core InMemory limitations and Testcontainers isolation/pinning. |
| `currency-hedging-management` | Removed arbitrary revenue/percentage triggers and provider feature/menu claims. Replaced them with exposure-based treasury assessment, derivative/liquidity/counterparty controls, IAS 21/IFRS 9 accounting caveats, provider eligibility checks, and qualified-advice boundaries. Risk elevated to high. |

## Behavioral scenarios added

- `batch10-council-perspective-independence`
- `batch10-codex-version-and-missing-adapter`
- `batch10-counterparty-channel-policy`
- `batch10-coupon-concurrency-idempotency`
- `batch10-cpp-lifetime-and-version`
- `batch10-cpp-sanitizer-matrix`
- `batch10-crosssell-privacy-incrementality`
- `batch10-crosspost-publish-approval`
- `batch10-csharp-framework-licensing`
- `batch10-currency-hedging-risk`

Deterministic registry/content regression assertions were added. Model-backed behavioral evaluation is still skipped on ordinary CI when `OPENAI_API_KEY` is unavailable.

## Primary references consulted

- OpenAI Codex CLI releases: https://github.com/openai/codex/releases
- Codex CLI security/sandboxing: https://developers.openai.com/codex/security
- Shopify Scripts sunset: https://help.shopify.com/en/manual/checkout-settings/script-editor
- Shopify Functions discount API: https://shopify.dev/docs/api/functions/latest/discount
- BigCommerce Promotions API: https://developer.bigcommerce.com/docs/rest-management/promotions
- C++ Core Guidelines: https://github.com/isocpp/CppCoreGuidelines
- C++ draft standard: https://eel.is/c++draft/
- GoogleTest: https://google.github.io/googletest/
- CMake CTest: https://cmake.org/cmake/help/latest/manual/ctest.1.html
- Clang AddressSanitizer: https://clang.llvm.org/docs/AddressSanitizer.html
- Clang ThreadSanitizer: https://clang.llvm.org/docs/ThreadSanitizer.html
- FTC, Bringing Dark Patterns to Light: https://www.ftc.gov/reports/bringing-dark-patterns-light
- ICO, profiling guidance: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/rights-related-to-automated-decision-making-including-profiling/
- X API: https://docs.x.com/x-api
- Meta Instagram Content Publishing API: https://developers.facebook.com/docs/instagram-platform/content-publishing/
- .NET support policy: https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core
- xUnit v3: https://xunit.net/docs/getting-started/v3/
- Fluent Assertions licensing: https://fluentassertions.com/license/
- IAS 21: https://www.ifrs.org/issued-standards/list-of-standards/ias-21-the-effects-of-changes-in-foreign-exchange-rates/
- IFRS 9: https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/
- Stripe multi-currency payouts: https://docs.stripe.com/payouts/multicurrency-settlement

## Status decision

All ten move from `proposed` to `reviewed`. `currency-hedging-management` is raised to high risk; `cross-sell-upsell-engine` is raised to medium. The Codex adapter absence and stale tested-version pin remain explicit limitations, not a claimed integration pass.
