# APInex behavioral evaluation

The opt-in model-backed behavioral suite uses APInex's OpenAI-compatible Chat
Completions API. It defaults to the Free-category model
`free/deepseek-v4.1-flash`; override it with `APINEX_MODEL` only when the
replacement model is also listed as Free in APInex's current catalog.

## Local execution

1. Create an APInex API key and export it as `APINEX_API_KEY`.
2. Run:

   ```sh
   APINEX_MODEL=free/deepseek-v4.1-flash python scripts/run_behavioral_eval.py
   ```

The default API root is `https://api.apinex.bond/v1`. Set
`APINEX_BASE_URL` only when using an explicitly trusted compatible endpoint.

## GitHub Actions

Add a repository Actions secret named `APINEX_API_KEY`, then manually dispatch
**Skills CI** with `run_behavioral=true`. The workflow pins the default model
to `free/deepseek-v4.1-flash`.

The runner does not fall back to a paid model if the free model is unavailable,
rate-limited, or returns an error. Such a run fails rather than silently
spending from a paid balance. APInex Free-category access is subject to the
provider's current account eligibility, allowance, check-in and rate limits;
"Free" does not imply unlimited or guaranteed availability.

The runner sends skill text and behavioral prompts to APInex. Do not include
secrets, customer data, or confidential production material in test cases.
