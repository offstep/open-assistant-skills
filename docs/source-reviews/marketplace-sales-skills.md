# Marketplace sales skills — source review

Date: 2027-01-02
Target library: https://github.com/offstep/open-assistant-skills

## Included

### 1. selling-skills — eBay + Facebook Marketplace
- Source: https://github.com/pauljones0/ebay-seller-skill
- License: MIT; source LICENSE retained in each adapted skill folder.
- Reviewed files: README.md, LICENSE, ebay-seller/SKILL.md, fbm-seller/SKILL.md.
- Decision: adapt two distinct workflows as `ebay-seller-operations` and `facebook-marketplace-seller`.
- Excluded from import: helper scripts, local tracking repo scaffold, unofficial Facebook CLI assumptions, Messenger Companion, location/currency defaults, browser fallback and unattended autopilot.
- Safety adaptation: exact external writes require verified official capability and applicable explicit mandate; default review gate remains.

### 2. Crossmart
- Public docs: https://docs.crossmart.io/agents/skill/ and https://docs.crossmart.io/agents/
- Skill source directory is documented as residing in the Crossmart repository, but the upstream docs state that the skill folder is private for now.
- Public docs identify the skill license as MIT-0. The Crossmart application repository is separately AGPL-3.0; do not confuse the two.
- Decision: author an independent `crossmart-channel-operations` guide from public MCP/API documentation. Do not copy the private upstream skill folder or Crossmart application code.
- Runtime requirements: authenticated workspace connection, verified channel status, role/scope checks, proposal/review flow and read-back reconciliation.

## Excluded / external-only

### 3. Nexscope eCommerce Skills
- Candidate: https://github.com/nexscope-ai/nexscope-ecommerce-skills
- Current repository documentation identifies the collection as proprietary and states that API-backed use requires valid Nexscope access; no redistribution license was found.
- Decision: do not copy skill contents. Link/reference only until Nexscope supplies a redistribution license or explicit permission.
- Important distinction: a separate repository named https://github.com/nexscope-ai/eCommerce-Skills publishes an MIT license. It is not assumed to be the same repository/collection and is not bulk-imported here. The existing library already contains 181 e-commerce skills from finsilabs/awesome-ecommerce-skills and has overlap risk; any further Nexscope selection requires per-skill deduplication and review.

### 4. Sell Hub
- No authoritative, uniquely identifiable Agent Skills repository was verified for the candidate name during this review.
- Decision: no content imported and no repository guessed. Revisit only when a canonical source URL is available.

## Existing coverage / deduplication

The library already contains 181 proposed skills from finsilabs/awesome-ecommerce-skills, including:
- `marketplace-advertising`
- `marketplace-building`
- `marketplace-connectors`
- `marketplace-fee-reconciliation`

It also contains the general `marketplace-channel-operations` skill. The three new skills are channel-specific complements, not replacements. No existing skill ID was overwritten.

## Readiness

All three new skills are registered as `proposed`. Structural CI can validate files and registry consistency; model-backed behavioral evaluations remain a separate step and must not be claimed unless executed with recorded output. No marketplace account, MCP credential, seller API key, listing, buyer message, order, payment or advertising campaign was connected or operated by this import.
