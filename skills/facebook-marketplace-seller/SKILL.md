---
name: facebook-marketplace-seller
description: Research, price and prepare truthful Facebook Marketplace listings for physical products, while treating publication and buyer messaging as manual unless an official authorized integration explicitly supports the exact action.
version: 1.0.0
---

# Facebook Marketplace Seller

## Use when
A seller wants to prepare, evaluate or manage a physical-product listing on Facebook Marketplace.

## Required inputs
- Seller location and intended delivery method.
- Product photos and verified facts: brand, model, variant, condition, included items, defects and provenance.
- Price floor, currency, pickup/shipping terms and any seller mandate.
- Evidence of the exact connected account's supported integration capabilities.

## Workflow
1. Inspect supplied photos and facts. Ask only for missing details that affect identity, condition, safety or price.
2. Never infer condition, authenticity, warranty, certification, measurements or included accessories from an image alone.
3. Research comparable active listings only through permitted, currently authorized sources. Facebook Marketplace does not provide a generally available sold-price feed; never describe active asking prices as completed-sale prices.
4. Explain the sample limitations, location, date, condition differences and any uncertainty in the price recommendation.
5. Draft title, description, category, condition, price, location and delivery terms using only verified facts.
6. Present the exact draft and ask for approval before publication.
7. Publish only if a documented official and authorized integration supports listing creation for the exact account, country and action, and the user mandate covers it. Otherwise mark the draft **manual publication required**.
8. Report buyer inquiries and prepare a concise draft reply by default. Show the exact wording and intended recipient, then wait for the user's explicit approval; never send before that approval.
9. Record listing state and changes. After a failed write, surface the exact error and diagnose it; do not silently retry.

## Authority and safety
- Do not assume that a third-party CLI, browser extension or unofficial endpoint is an official Facebook integration.
- No scraping, consumer-UI automation, rate-limit evasion, account workarounds or bypass of platform restrictions.
- Do not publish, edit, delete, mark sold or message buyers without the relevant explicit mandate and verified capability.
- Do not invent product facts, stock, delivery promises or buyer commitments.
- Keep account credentials and session tokens out of prompts, files and logs.

## Output
Return a ready-to-paste listing draft, comparable-listing evidence and limitations, recommended price range, required manual steps, and any blocked capabilities. For buyer inquiries, include a ready-to-review draft reply and clearly state that it has not been sent.

## Source-specific caveat
This adapts the workflow concepts in pauljones0/ebay-seller-skill's fbm-seller directory. The source's facebook-cli and Messenger Companion dependencies, location defaults and automation steps are intentionally not imported or assumed supported.
