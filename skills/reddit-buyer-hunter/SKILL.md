---
name: reddit-buyer-hunter
description: Find recent public Reddit discussions where people actively ask for a product, service, or recommendation; qualify buyer intent, assess thread competition, and draft a genuinely helpful response. Use when asked to find Reddit prospects or buying-intent discussions.
version: 0.4.0
---

# Reddit Buyer Hunter

## Purpose

Discover a broad catalogue of public Reddit discussions in which people ask for, compare, seek, or signal demand for a product, service, provider, or solution matching the user's offer. Search across a wide and relevant range of subreddits and post formats, while giving the strongest priority to the newest verified discussions.

This skill supports research, drafting, and — only when a suitable authorized Reddit action tool is available — publishing an individually approved public comment or sending an individually approved direct message. It never performs unattended outreach, bulk messaging, or repeated promotional posting.

## Use when

- The user wants to find people publicly asking for a product or service.
- The user wants Reddit demand signals, buyer-intent discussions, or relevant recommendation requests.
- The user wants response drafts tailored to real discussions.
- The user explicitly authorizes a specific Reddit comment or direct message to be sent, and an approved posting capability is available.
- The user wants help managing an ongoing prospect conversation using its public thread or authorized message context.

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

Build a broad, offer-specific subreddit catalogue rather than relying on a handful of obvious communities. Search across multiple relevant community families and publication formats, then prioritize the newest verified posts. Use 8–12 distinct search angles as a starting point for a normal sweep; expand when the offer spans multiple markets or formats. This is a coverage target, not a claim of exhaustive crawling. Prefer specific subreddit and phrase combinations. Where useful, query Reddit's own public search interface manually through the browser. Do not assume that a search URL or query parameter works unless the page actually returns results.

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

### 2. Build the subreddit and publication catalogue

Identify relevant subreddits in several layers:
- **Core communities:** directly dedicated to the user's product, service, or customer segment.
- **Adjacent communities:** communities where the target customer discusses the underlying problem or workflow.
- **Buyer/recommendation communities:** communities explicitly used for recommendations, reviews, hiring, or finding providers.
- **General communities:** larger topic communities where the relevant question may appear, provided their rules and topic fit permit it.
- **Geographic/language communities:** include only when the user has a relevant target geography or language.

Do not assume that a fixed list of subreddit names is complete. Discover candidate communities from search results, Reddit's public community discovery, and relevant cross-links where accessible. Verify that each community is active and topically relevant before using it. Exclude unrelated or inactive communities and record why.

Search across different publication formats and intent signals, not only titles containing “looking for”: recommendation requests, provider/vendor requests, comparison posts, “anyone know” questions, problem statements seeking help, requests for quotes/pricing, tool alternatives, project briefs, hiring/subcontracting posts, and explicit requests to buy. Keep these formats separately classified so a job post or subcontracting request is not misrepresented as a final-customer lead.

### 3. Discover candidate discussions

Use available web search or Reddit's public search interface, with queries across the subreddit catalogue and buyer-intent angles. Collect canonical public Reddit post URLs from visible results. Search multiple relevant communities and formats before concluding that coverage is thin. Record the exact query, source, retrieval time, and which communities/formats it covered. Treat the result set as a sample, not a complete crawl.

A date filter in a discovery query is only a search hint. Verify the actual publication date from the post data before classifying freshness.

### 4. Filter for genuine asks

Keep only discussions whose title or body shows a real request relevant to the offer. Exclude:
- self-promotion, affiliate posts, advertisements, and vendor pitches;
- career, homework, or hobby discussions unrelated to the offer;
- generic informational questions with no plausible product or service fit;
- posts outside the user's stated scope.

Do not force-fit the user's offer. Mark uncertain cases as partial or exclude them.

### 5. Read and verify each candidate

Open the public post using an available page reader/browser and inspect the post content and visible comments. If page access fails, do not infer the missing content. Capture:
- canonical post URL and subreddit;
- title and relevant request excerpt;
- actual publication timestamp/date and timezone if available;
- retrieval timestamp;
- comment count and relevant existing answers;
- whether the author appears to have received a useful answer already.

If the source does not provide a date, mark freshness as unknown and do not present the post as recent. If comments are unavailable, mark competition as unknown. Never infer missing fields.

### 6. Apply the freshness gate

Default window: the last 7 days, measured from the verified publication date at the time of the sweep. Within that window, use recency tiers:
- **Breaking/recent:** 0–24 hours — highest visibility and first review priority.
- **Fresh:** 1–3 days — high priority.
- **Recent:** 4–7 days — include, but rank below newer comparable posts.

- Sort primarily by verified publication time, then by offer fit and buying intent. Do not let a weaker post outrank a strong, recent buying-intent post merely because it is newer.
- Keep posts within the requested window in the main results.
- Exclude older posts from the primary prospect list; optionally show a small older-backlog section only when useful and clearly label it stale.
- Put posts with unknown dates in a separate unverified section, if useful.
- Report how many candidates were excluded as stale or undated.
- When the user asks for “recent” without specifying a window, retain the 7-day default and highlight posts from the last 24 hours and last 3 days.

If the user specifies another time window, use that instead and state it.

### 7. Qualify intent and competition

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

### 8. Draft a helpful reply

For strong and partial fits only:
- answer the actual question first;
- offer useful context or a fair comparison of 2–3 options when evidence supports it;
- mention the user's offer transparently and only when genuinely relevant;
- disclose affiliation or commercial interest where applicable;
- avoid fake familiarity, pressure, exaggerated claims, fabricated testimonials, or unsupported superiority claims;
- follow the subreddit's rules and the discussion's tone.

Draft one response per qualified discussion. If a natural, useful response cannot be written without a hard sell, recommend not replying.


### 9. Manage the conversation

For a qualified prospect, maintain a compact conversation record containing only what is necessary:
- public post URL or authorized conversation/thread identifier;
- the prospect's stated need and explicit buying signals;
- the user's relevant offer, constraints, and claims that can be substantiated;
- messages already sent or drafted and their status (draft, approved, sent, failed);
- the next appropriate step (answer, clarify, quote, pause, or close).

When a prospect replies, read only the relevant conversation context available through an authorized capability. Draft a contextual response that answers the latest message, avoids repeating earlier pitches, and does not invent commitments, prices, delivery times, case studies, or guarantees. Handle objections honestly. If the prospect is not interested, asks to stop, or the conversation becomes hostile, stop outreach and record the opt-out/status without further contact.

### 10. Publish a public comment or send a DM — approval-gated

External interaction is an optional capability, not guaranteed by this skill. Before attempting any action:
1. Inspect the runtime for an actual authorized Reddit posting/messaging tool or an explicitly permitted browser interaction. Do not invent endpoints or assume web search/page reading can publish.
2. Verify the exact target, subreddit rules, thread context, whether commercial replies are allowed, and whether the author has asked not to receive DMs.
3. Prepare the exact message and show the destination, channel (public comment or DM), and full text to the user.
4. Obtain explicit approval for that exact message and destination. Approval to research or draft is not approval to send. Any material edit, different recipient, or different channel requires renewed approval.
5. Send once, only through the authorized capability. Report success only after the tool confirms it; otherwise report failure or unavailable capability. Record the returned permalink/identifier if provided.

**Public comments**
- Prefer a genuinely useful public reply when the thread invites answers and subreddit rules permit it.
- Be transparent about the user's commercial interest. Do not pose as an independent customer or fabricate experience.
- Do not post generic copy-paste replies, duplicate comments, irrelevant links, or promotional comments where self-promotion is prohibited.
- Do not comment on a thread that is locked, archived, removed, or otherwise unavailable for replies.

**Direct messages**
- Default to a public helpful answer rather than a cold DM.
- Send a DM only when the author explicitly invites private contact, asks to be contacted, or the user provides a clear legitimate reason and the platform/community rules permit it. Never DM users who say “no DMs”, “no private messages”, or equivalent.
- Do not send unsolicited bulk DMs, scrape usernames for outreach, evade blocks, or continue after a refusal/opt-out.
- Keep messages individually relevant, brief, transparent, and non-deceptive.

**Rate and repetition controls**
- One approved action per approval; no batch send based on a blanket instruction.
- Respect platform rate limits and any community-specific frequency restrictions. If limits are unknown, act conservatively and stop on warnings, errors, or restrictions.
- Never rotate accounts, proxies, identities, or wording to evade spam controls.
- No autonomous follow-up timer or repeated nudges. A follow-up requires fresh context and explicit approval.

## Prioritization

Rank candidates using these dimensions:
1. offer fit;
2. buying intent;
3. freshness (show the recency tier and exact date/time);
4. competition level;
5. evidence completeness.

Within similar fit and intent, place newer verified posts first. Keep the broad catalogue visible in the sweep summary: report communities discovered, communities searched, query angles run, publication formats covered, candidate URLs found, and posts actually inspected. Never imply that the catalogue is complete if the runtime only sampled search results or a subset of pages.

Explain the ranking in plain language. Do not present a numerical score as objective truth unless a scoring rubric and weights are explicitly shown.

## Output contract

Return:

| Priority | Discussion | Subreddit | Published | Fit | Intent | Competition | Why it qualifies |
|---|---|---|---|---|---|---|---|

Then provide a separate draft reply for each strong/partial candidate, with its post URL. For any proposed external action, include the channel, exact destination, complete message, and approval status. Track sent/draft/failed distinctly; never label a draft as sent.

Finish with a sweep summary:
- subreddit communities discovered and communities actually searched;
- publication formats and buyer-intent angles covered;
- query count and search providers/interfaces used;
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
- External actions are disabled unless an authorized runtime capability exists and the user explicitly approves the exact action, destination, and message.
- Require human approval before every public comment and every DM; a general standing instruction is not sufficient for batch outreach.
- Do not vote, follow, scrape profiles, or collect contact lists.
- Respect subreddit rules, Reddit terms, rate limits, user opt-outs, blocks, and platform restrictions. Never bypass enforcement or anti-spam controls.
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

- 0.4.0 — Adds conversation management and optional approval-gated public comments/DMs when an authorized posting capability exists; no autonomous or bulk outreach. Lifecycle status: proposed; live behavioral tests pending.
- 0.3.0 — Broader subreddit/community and publication-format catalogue, with explicit 24-hour / 3-day / 7-day recency tiers and coverage reporting. Native-first; no paid MCP required. Lifecycle status: proposed; live behavioral tests pending.
- 0.2.0 — Native-first implementation: web search and page reading are the default; Bright Data is optional, not required. Lifecycle status: proposed; live behavioral tests pending.
- 0.1.0 — Initial repository adaptation.
