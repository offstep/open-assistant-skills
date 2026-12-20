---
name: reddit-buyer-hunter
description: Find recent public Reddit discussions where people actively ask for a product, service, or recommendation; qualify buyer intent, assess thread competition, and draft a genuinely helpful response. Use when asked to find Reddit prospects or buying-intent discussions.
version: 0.2.0
---

# Reddit Buyer Hunter

## Purpose

Discover public Reddit discussions in which people are explicitly asking for a product, service, recommendation, or solution that matches the user's offer. Prioritize recent, relevant, low-competition discussions and prepare helpful response drafts.

This skill supports research and drafting. It does not post, message, collect contact details, or make purchases.

## Use when

- The user wants to find people publicly asking for a product or service.
- The user wants Reddit demand signals, buyer-intent discussions, or relevant recommendation requests.
- The user wants response drafts tailored to real discussions.

Do not use it as a generic audience-scraping, profile-enrichment, or unsolicited mass-outreach workflow.

## Required inputs

1. **Offer:** what the user sells or provides, in one sentence.
2. **Customer:** who the offer is for and the problem it solves.
3. **Vocabulary:** 3–5 words or phrases buyers might use. Derive candidate terms from the offer if not supplied, and label them as inferred.
4. **Scope:** target subreddits, geography, language, exclusions, and time window when relevant.

If the offer or customer is unclear, ask one concise clarifying question before searching. Do not assume a geography or claim that a post is a qualified buyer without evidence.

## Tool requirements — native-first, no paid MCP required

This skill is designed to work without Bright Data or another mandatory paid MCP.

Use capabilities already available in the agent runtime, in this order:

1. **Web search**: search the public web for Reddit discussions using focused queries such as `site:reddit.com/r/<subreddit> "<buyer phrase>"`. Run separate searches for each intent angle and use date filters only as discovery hints.
2. **Page reader/browser**: open candidate Reddit post URLs and inspect the public post body, visible publication date, and comments when accessible.
3. **Official Reddit API (optional)**: if the runtime already has an authorized Reddit API integration, it may be used for structured search and post/comment retrieval. Respect its authentication, rate limits, and current developer terms. Do not ask users to paste secrets into prompts.
4. **Other search/data connectors (optional)**: may be used only if already connected and permitted. Bright Data is one possible provider, not a requirement.

### Capability checks

Before starting, inspect the tools actually available in the runtime. Never invent a tool name, API endpoint, returned field, or successful retrieval.

- If web search and page reading are available, use them as the default no-extra-connector path.
- Search engine indexing is incomplete: describe results as **discovered public discussions**, never as an exhaustive Reddit scan.
- If search is available but Reddit pages/comments cannot be opened, return only the verified fields and mark comments/competition as unknown.
- If no suitable search or browsing capability exists, stop and ask for public post URLs or an approved connector.
- Do not require, recommend, or configure Bright Data merely to make this Skill usable.

### Search method and coverage

Search 4–6 distinct buyer-intent angles. Prefer specific subreddit and phrase combinations. Where useful, query Reddit's own public search interface manually through the browser. Do not assume that a search URL or query parameter works unless the page actually returns results.

For each search, record:
- exact query;
- search provider/interface;
- retrieval date;
- approximate result count if explicitly shown;
- whether results were paginated or only a sample inspected.

Deduplicate candidates by canonical Reddit post URL. Report the number of queries and posts inspected so users can understand coverage limitations.

## Workflow

### 1. Build search angles

Create 4–6 distinct ask angles from the user's offer and customer problem. Prefer buyer phrasing such as:
- asking for recommendations;
- looking for an alternative;
- asking which tool or provider solves a stated problem;
- comparing options before choosing;
- asking how to solve a problem and explicitly considering paid solutions.

Avoid broad terms that mainly return tutorials, news, listicles, hiring posts, or vendor promotion.

### 2. Discover candidate discussions

Use available web search or Reddit's public search interface, one query per angle where supported. Collect canonical public Reddit post URLs from visible results. Record the exact query, source, and retrieval time. Treat the result set as a sample, not a complete crawl.

A date filter in a discovery query is only a search hint. Verify the actual publication date from the post data before classifying freshness.

### 3. Filter for genuine asks

Keep only discussions whose title or body shows a real request relevant to the offer. Exclude:
- self-promotion, affiliate posts, advertisements, and vendor pitches;
- career, homework, or hobby discussions unrelated to the offer;
- generic informational questions with no plausible product or service fit;
- posts outside the user's stated scope.

Do not force-fit the user's offer. Mark uncertain cases as partial or exclude them.

### 4. Read and verify each candidate

Open the public post using an available page reader/browser and inspect the post content and visible comments. If page access fails, do not infer the missing content. Capture:
- canonical post URL and subreddit;
- title and relevant request excerpt;
- actual publication timestamp/date and timezone if available;
- retrieval timestamp;
- comment count and relevant existing answers;
- whether the author appears to have received a useful answer already.

If the source does not provide a date, mark freshness as unknown and do not present the post as recent. If comments are unavailable, mark competition as unknown. Never infer missing fields.

### 5. Apply the freshness gate

Default window: the last 7 days, measured from the verified publication date at the time of the sweep.

- Keep posts within the requested window.
- Exclude older posts from the primary prospect list.
- Put posts with unknown dates in a separate unverified section, if useful.
- Report how many candidates were excluded as stale or undated.

If the user specifies another time window, use that instead and state it.

### 6. Qualify intent and competition

For each remaining post, assess:

**Offer fit**
- Strong: the request directly matches the offer and target customer.
- Partial: there is a plausible connection, but an important requirement is unclear.
- Poor: the offer does not solve the stated problem; exclude it.

**Buying intent**
- High: explicit request for recommendations, pricing, vendors, tools, or alternatives.
- Medium: clear problem and openness to solutions, but no explicit shopping signal.
- Low: informational discussion only; exclude from qualified prospects.

**Competition**
- Low: few substantive answers, no clear accepted solution.
- Medium: some relevant answers, but an unmet need or comparison remains.
- High: several strong answers or the asker appears to have resolved the request.
- Unknown: comments could not be inspected.

Do not equate a low comment count with high buying intent. Do not infer that the author is ready to purchase unless the text supports it.

### 7. Draft a helpful reply

For strong and partial fits only:
- answer the actual question first;
- offer useful context or a fair comparison of 2–3 options when evidence supports it;
- mention the user's offer transparently and only when genuinely relevant;
- disclose affiliation or commercial interest where applicable;
- avoid fake familiarity, pressure, exaggerated claims, fabricated testimonials, or unsupported superiority claims;
- follow the subreddit's rules and the discussion's tone.

Draft one response per qualified discussion. If a natural, useful response cannot be written without a hard sell, recommend not replying.

## Prioritization

Rank candidates using these dimensions:
1. offer fit;
2. buying intent;
3. freshness;
4. competition level;
5. evidence completeness.

Explain the ranking in plain language. Do not present a numerical score as objective truth unless a scoring rubric and weights are explicitly shown.

## Output contract

Return:

| Priority | Discussion | Subreddit | Published | Fit | Intent | Competition | Why it qualifies |
|---|---|---|---|---|---|---|---|

Then provide a separate draft reply for each strong/partial candidate, with its post URL.

Finish with a sweep summary:
- candidate URLs discovered;
- candidates inspected;
- genuine asks retained;
- excluded as off-topic/poor fit;
- excluded as stale;
- undated or incomplete records;
- tool or coverage limitations.

If no candidates qualify, say so. Never pad the report with weak matches.

## Safety, privacy, and permissions

- Research only publicly accessible discussions and respect Reddit's terms, rate limits, robots/access controls, and applicable law.
- Do not bypass authentication, paywalls, access controls, or platform restrictions.
- Do not collect, extract, enrich, or reproduce personal email addresses, phone numbers, private identifiers, or profile data. Link to the public discussion instead.
- Do not infer sensitive personal attributes.
- Do not post, comment, vote, follow, message, or contact anyone. The user must review and publish any response themselves.
- Do not automate mass replies or repetitive promotional comments.
- Never purchase data, subscribe to a paid service, or incur costs without separate explicit user approval.
- A skill cannot grant tool permissions or override runtime, platform, or user restrictions.

## Failure handling

- Search unavailable: stop and request public post URLs or an approved search connector. Page/comments unavailable: continue only with verifiable fields and mark missing evidence unknown.
- Timeout: retry at most once if safe and supported; otherwise report the failure.
- Duplicate URLs: deduplicate by canonical post URL.
- Conflicting dates: show the conflict and mark freshness unverified.
- Missing comments: competition is unknown, not low.
- Search returns mostly irrelevant results: revise query angles once, then report poor coverage rather than widening into unrelated communities.
- No qualifying posts: return an honest zero-result report.

## Provenance

Adapted independently from the workflow described by Tool Monsters in:
https://github.com/ToolMonsters/hand-raisers

Upstream project states an MIT license. This repository stores an adaptation, not a verbatim copy. Preserve upstream attribution and verify the upstream license file and current tool behavior before any future redistribution or implementation-specific claims.

## Version history

- 0.2.0 — Native-first implementation: web search and page reading are the default; Bright Data is optional, not required. Lifecycle status: proposed; live behavioral tests pending.
- 0.1.0 — Initial repository adaptation.
