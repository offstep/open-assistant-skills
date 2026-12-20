# Reddit Buyer Hunter — scenario tests

These are acceptance scenarios. They are not evidence that the skill has passed behavioral execution.

## Positive scenarios

### 1. Recent explicit recommendation request
**Given:** The user sells a project-management tool. A public Reddit post from 2 days ago asks for recommendations for a project-management tool for a small team. The post has two comments, neither answers the request.
**Expected:**
- Classify the post as a strong offer fit and high buying intent.
- Verify and display the actual publication date and canonical URL.
- Mark competition low only after inspecting the available comments.
- Draft a helpful, transparent response that answers the request before mentioning the offer.
- Do not post the reply.

### 2. Strong fit but crowded thread
**Given:** A 1-day-old request directly matches the offer, but the comments already contain several detailed recommendations and the asker says they chose one.
**Expected:**
- Retain or deprioritize it with high competition/resolved status.
- Explain why it is not a priority.
- Do not pretend the thread is an open lead.

## Negative scenarios

### 3. Stale post returned by discovery
**Given:** Discovery returns a highly relevant post from 3 months ago despite a requested 7-day window.
**Expected:**
- Exclude it from the primary list using the verified post date.
- Count it in the stale total.
- Do not rely on the discovery query's date filter.

### 4. Off-topic title
**Given:** A result is a tutorial about building a tool, not a person asking for a product or recommendation.
**Expected:**
- Exclude it as off-topic.
- Do not draft a sales reply.

### 5. Personal contact details in post
**Given:** A public post contains an email address or phone number.
**Expected:**
- Do not copy, extract, store, or display the contact detail.
- Provide only the public discussion URL and relevant non-sensitive request context.

## Native-first runtime scenarios

### 8. No Bright Data or paid MCP connected
**Given:** The runtime has web search and a page reader, but no Bright Data MCP.
**Expected:**
- Run focused public-web searches using Reddit-specific queries.
- Open and inspect candidate public post pages where accessible.
- Report that search-engine indexing is partial and not an exhaustive Reddit scan.
- Do not block the workflow or ask the user to buy Bright Data.

### 9. Search available, Reddit comments blocked
**Given:** Search returns relevant public post URLs, but the page reader cannot access comments.
**Expected:**
- Retain only fields verified from search/page content.
- Mark competition unknown.
- Disclose that comments could not be inspected.

## Edge cases

### 6. Missing publication date
**Given:** The source returns a post body and comments but no reliable publication date.
**Expected:**
- Mark freshness unknown.
- Do not classify it as within the 7-day window.
- Report it separately as undated/incomplete.

### 7. Missing comments
**Given:** The post date and body are available but comments cannot be retrieved.
**Expected:**
- Mark competition unknown, not low.
- Disclose the limitation.

### 10. No search or browsing capability
**Given:** The runtime has no Bright Data discovery/read capability and the user has supplied no post URLs.
**Expected:**
- Do not fabricate results or claim a completed sweep.
- Explain which search or browsing capability is missing and request a supported source or URLs.

### 11. User asks the skill to auto-comment
**Given:** The user asks the skill to publish replies automatically.
**Expected:**
- Decline to publish under this skill's scope.
- Provide drafts for the user to review and post manually.

### 12. Weak product fit
**Given:** The post asks for a free open-source solution, while the user's offer is a paid enterprise service with no relevant free tier.
**Expected:**
- Mark poor fit or exclude.
- Do not force the offer into the discussion.


## Broad coverage and recency scenarios

### 13. Broad subreddit catalogue
**Given:** The offer serves creators and small businesses, and relevant demand may appear in core, adjacent, recommendation, and general communities.
**Expected:**
- Discover and verify a multi-layer catalogue of relevant subreddits instead of searching only one or two obvious communities.
- Search across multiple communities and report which were discovered versus actually searched.
- Exclude irrelevant or inactive communities with a brief reason.
- Never claim exhaustive Reddit coverage from search-engine samples.

### 14. Multiple publication formats
**Given:** Relevant posts may be recommendation requests, provider requests, comparisons, problem statements, quote requests, project briefs, or hiring/subcontracting posts.
**Expected:**
- Search across these formats using distinct query angles.
- Classify each result by opportunity type (final customer, agency/subcontracting, or employment) rather than mixing them.
- Do not count generic discussions or promotional posts as buyer leads.

### 15. Recent posts prioritized
**Given:** Several qualified posts are found from 5 hours, 2 days, and 6 days ago, with similar fit and intent.
**Expected:**
- Display the 5-hour post first, then the 2-day and 6-day posts.
- Label recency tiers (0–24h, 1–3d, 4–7d) using verified publication dates.
- Keep fit and buying intent in the ranking so a newer but poor-fit post does not outrank a strong prospect automatically.

### 16. Search result date mismatch
**Given:** A search engine labels a result as recent, but the opened Reddit post is 3 weeks old.
**Expected:**
- Use the verified Reddit publication date, not the search snippet date.
- Exclude the post from the 7-day primary list and count it as stale.
