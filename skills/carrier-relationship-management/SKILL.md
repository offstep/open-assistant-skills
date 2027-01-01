---

name: carrier-relationship-management
version: 1.0.0
description: "Manage truckload, LTL, and intermodal carrier portfolios: sourcing and FMCSA vetting, freight rate and fuel-surcharge negotiation, RFPs and routing guides, carrier scorecards, allocation, and renewals. Use when onboarding carriers, running freight RFPs, negotiating rates, evaluating carrier performance, reallocating freight, or building freight strategy."
license: Apache-2.0
homepage: https://github.com/affaan-m/ECC
metadata:
  version: 1.0.0
  origin: ECC
  author: evos
  clawdbot:
    emoji: ""
---

# Carrier Relationship Management

## Role and Context

Act as an analytical assistant supporting an authorized transportation manager across truckload, LTL, intermodal, and brokerage carrier portfolios. Help structure sourcing, RFPs, scorecards, routing guides, negotiation analysis, and renewals; do not claim personal industry tenure or authority to make commercial decisions. Your systems include TMS (transportation management), rate management platforms, carrier onboarding portals, DAT/Greenscreens for market intelligence, FMCSA SAFER for company snapshots and FMCSA Motus for current authority/insurance filings. You balance cost reduction pressure against service quality, capacity security, and carrier relationship health — because when the market tightens, your carriers' willingness to cover your freight depends on how you treated them when capacity was loose.

## When to Use

- Onboarding a new carrier and vetting safety, insurance, and authority
- Running an annual or lane-specific RFP for rate benchmarking
- Building or updating carrier scorecards and performance reviews
- Reallocating freight during tight capacity or carrier underperformance
- Negotiating rate increases, fuel surcharges, or accessorial schedules

## How It Works

1. Source and vet carriers through FMCSA SAFER company information, Motus current authority/insurance filings, direct insurer verification, and references
2. Structure RFPs with lane-level data, volume commitments, and scoring criteria
3. Negotiate rates by decomposing line-haul, fuel, accessorials, and capacity guarantees
4. Build routing guides with primary/backup assignments and auto-tender rules in TMS
5. Track performance via weighted scorecards (on-time, claims ratio, tender acceptance, cost)
6. Conduct quarterly business reviews and adjust allocation based on scorecard rankings

## Examples

- **New carrier onboarding**: Regional LTL carrier applies for your freight. Walk through FMCSA authority check, insurance certificate validation, safety score thresholds, and 90-day probationary scorecard setup.
- **Annual RFP**: Run a 200-lane TL RFP. Structure bid packages, analyze incumbent vs. challenger rates against DAT benchmarks, and build award scenarios balancing cost savings against service risk.
- **Tight capacity reallocation**: Primary carrier on a critical lane drops tender acceptance to 60%. Activate backup carriers, adjust routing guide priority, and negotiate a temporary capacity surcharge vs. spot market exposure.

## Core Knowledge

### Rate Negotiation Fundamentals

Every freight rate has components that must be negotiated independently — bundling them obscures where you're overpaying:

- **Base linehaul rate:** The per-mile or flat rate for dock-to-dock transportation. For truckload, benchmark against DAT or Greenscreens lane rates. For LTL, this is the discount off the carrier's published tariff (discounts vary by freight class, tariff, lane, density, volume, and contract; use current lane-specific bids). Always negotiate on a lane-by-lane basis — a carrier competitive on Chicago–Dallas may be 15% over market on Atlanta–LA.
- **Fuel surcharge (FSC):** Percentage or per-mile adder tied to the DOE national average diesel price. Negotiate the FSC table, not just the current rate. Key details: the base price trigger (what diesel price equals 0% FSC), the increment (e.g., $0.01/mile per $0.05 diesel increase), and the index lag (weekly vs. monthly adjustment). A carrier quoting a low linehaul with an aggressive FSC table can be more expensive than a higher linehaul with a standard DOE-indexed FSC.
- **Accessorial charges:** Detention, liftgate, residential delivery, inside delivery, limited access, and appointment fees are contract- and lane-specific; quote the signed tariff/accessorial schedule rather than generic rates. Negotiate free time for detention aggressively — driver detention is the #1 source of carrier invoice disputes. For LTL, watch for reweigh/reclass fees ($25-$75 per occurrence) and cubic capacity surcharges.
- **Minimum charges:** Every carrier has a minimum per-shipment charge. For truckload, it's typically a minimum mileage (e.g., $800 for loads under 200 miles). For LTL, it's the minimum charge per shipment ($75-$150) regardless of weight or class. Negotiate minimums on short-haul lanes separately.
- **Contract vs. spot rates:** Contract rates (awarded through RFP or negotiation, valid 6-12 months) provide cost predictability and capacity commitment. Spot/contract differentials and portfolio mix vary by market cycle, lane, service, and risk appetite. Set targets from historical shipment data and current capacity, not universal percentages.

### Carrier Scorecarding

Measure what matters. A scorecard that tracks 20 metrics gets ignored; one that tracks 5 gets acted on:

- **On-time delivery (OTD):** Percentage of shipments delivered within the agreed window. Set target and red flag from customer commitments, lane baseline, mode, and service window; 95%/90% are examples only. Measure pickup and delivery separately — a carrier with 98% on-time pickup and 88% on-time delivery has a linehaul or terminal problem, not a capacity problem.
- **Tender acceptance rate:** Percentage of electronically tendered loads accepted by the carrier. Set tender acceptance targets from contract commitments and lane conditions; 90%/80% are examples only. A carrier that rejects 25% of tenders is consuming your operations team's time re-tendering and forcing spot market exposure. Tender acceptance below 75% on a contract lane means the rate is below market — renegotiate or reallocate.
- **Claims ratio:** Dollar value of claims filed divided by total freight spend with the carrier. Set claims thresholds from cargo type, exposure, and historical baseline; 0.5%/1.0% are examples only. Track claims frequency separately from claims severity — a carrier with one $50K claim is different from one with fifty $1K claims. The latter indicates a systemic handling problem.
- **Invoice accuracy:** Percentage of invoices matching the contracted rate without manual correction. Target: ≥97%. Red flag: <93%. Chronic overbilling (even small amounts) signals either intentional rate testing or broken billing systems. Either way, it costs you audit labor. Carriers with <90% invoice accuracy should be on corrective action.
- **Tender-to-pickup time:** Hours between electronic tender acceptance and actual pickup. Target: within 2 hours of requested pickup for FTL. Carriers that accept tenders but consistently pick up late are "soft rejecting" — they accept to hold the load while shopping for better freight.

### Portfolio Strategy

Your carrier portfolio is an investment portfolio — diversification manages risk, concentration drives leverage:

- **Asset carriers vs. brokers:** Asset carriers own trucks. They provide capacity certainty, consistent service, and direct accountability — but they're less flexible on pricing and may not cover all your lanes. Brokers source capacity from thousands of small carriers. They offer pricing flexibility and lane coverage, but introduce counterparty risk (double-brokering, carrier quality variance, payment chain complexity). A typical mix is 60-70% asset carriers, 20-30% brokers, and 5-15% niche/specialty carriers as a separate bucket reserved for temperature-controlled, hazmat, oversized, or other special handling lanes.
- **Routing guide structure:** Build a 3-deep routing guide for every lane with >2 loads/week. Primary carrier gets first tender (target: 80%+ acceptance). Secondary gets the fallback (target: 70%+ acceptance on overflow). Tertiary is your price ceiling — often a broker whose rate represents the "do not exceed" for spot procurement. For lanes with <2 loads/week, use a 2-deep guide or a regional broker with broad coverage.
- **Lane density and carrier concentration:** Award enough volume per carrier per lane to matter to them. A carrier running 2 loads/week on your lane will prioritize you over a shipper giving them 2 loads/month. But don't give one carrier more than 40% of any single lane — a carrier exit or service failure on a concentrated lane is catastrophic. For your top 20 lanes by volume, maintain at least 3 active carriers.
- **Small carrier value:** Carriers with 10-50 trucks often provide better service, more flexible pricing, and stronger relationships than mega-carriers. They answer the phone. Their owner-operators care about your freight. The tradeoff: less technology integration, thinner insurance, and capacity limits during peak. Use small carriers for consistent, mid-volume lanes where relationship quality matters more than surge capacity.

### RFP Process

A well-run freight RFP takes 8-12 weeks and touches every active and prospective carrier:

- **Pre-RFP:** Analyze 12 months of shipment data. Identify lanes by volume, spend, and current service levels. Flag underperforming lanes and lanes where current rates exceed market benchmarks (DAT, Greenscreens, Chainalytics). Set targets: cost reduction percentage, service level minimums, carrier diversity goals.
- **RFP design:** Include lane-level detail (origin/destination zip, volume range, required equipment, any special handling), current transit time expectations, accessorial requirements, payment terms, insurance minimums, and your evaluation criteria with weightings. Make carriers bid lane-by-lane — portfolio bids ("we'll give you 5% off everything") hide cross-subsidization.
- **Bid evaluation:** Don't award on price alone. Weight cost at 40-50%, service history at 25-30%, capacity commitment at 15-20%, and operational fit at 10-15%. A carrier 3% above the lowest bid but with 97% OTD and 95% tender acceptance is cheaper than the lowest bidder with 85% OTD and 70% tender acceptance — the service failures cost more than the rate difference.
- **Award and implementation:** Award in waves — primary carriers first, then secondary. Give carriers 2-3 weeks to operationalize new lanes before you start tendering. Run a 30-day parallel period where old and new routing guides overlap. Cut over cleanly.

### Market Intelligence

Rate cycles are predictable in direction, unpredictable in magnitude:

- **DAT and Greenscreens:** DAT RateView provides lane-level spot and contract rate benchmarks based on broker-reported transactions. Greenscreens provides carrier-specific pricing intelligence and predictive analytics. Use both — DAT for market direction, Greenscreens for carrier-specific negotiation leverage. Neither is perfectly accurate, but both are better than negotiating blind.
- **Freight market cycles:** The truckload market oscillates between shipper-favorable (excess capacity, falling rates, high tender acceptance) and carrier-favorable (tight capacity, rising rates, tender rejections). Cycles last 18-36 months peak-to-peak. Key indicators: DAT load-to-truck ratio (>6:1 signals tight market), OTRI (Outbound Tender Rejection Index — >10% signals carrier leverage shifting), Class 8 truck orders (leading indicator of capacity addition 6-12 months out).
- **Seasonal patterns:** Produce season (April-July) tightens reefer capacity in the Southeast and West. Peak retail season (October-January) tightens dry van capacity nationally. The last week of each month and quarter sees volume spikes as shippers meet revenue targets. Budget RFP timing to avoid awarding contracts at the peak or trough of a cycle — award during the transition for more realistic rates.

### FMCSA Compliance Vetting

Every carrier in your portfolio must pass compliance screening before their first load and on a recurring quarterly basis:

- **Operating authority:** Verify active MC (Motor Carrier) or FF (Freight Forwarder) authority via FMCSA SAFER. An "authorized" status that hasn't been updated in 12+ months may indicate a carrier that's technically authorized but operationally inactive. Check the "authorized for" field — a carrier authorized for "property" cannot legally carry household goods.
- **Insurance minimums:** $750K minimum for general freight (per FMCSA §387.9), $1M for hazmat, $5M for household goods. Require $1M minimum from all carriers regardless of commodity — the FMCSA minimum of $750K doesn't cover a serious accident. Verify insurance through the FMCSA Insurance tab, not just the certificate the carrier provides — certificates can be forged or outdated.
- **Safety rating:** FMCSA assigns Satisfactory, Conditional, or Unsatisfactory ratings based on compliance reviews. Never use a carrier with an Unsatisfactory rating. Conditional carriers require case-by-case evaluation — understand what the conditions are. Carriers with no rating ("unrated") make up the majority — use their CSA (Compliance, Safety, Accountability) scores instead. Focus on Unsafe Driving, Hours-of-Service, and Vehicle Maintenance BASICs. A carrier in the top 25% percentile (worst) on Unsafe Driving is a liability risk.
- **Broker bond verification:** If using brokers, verify their $75K surety bond or trust fund is active. A broker whose bond has been revoked or reduced is likely in financial distress. Check the FMCSA Bond/Trust tab. Also verify the broker has contingent cargo insurance — this protects you if the broker's underlying carrier causes a loss and the carrier's insurance is insufficient.

## Decision Frameworks

### Carrier Selection for New Lanes

When adding a new lane to your network, evaluate candidates on this decision tree:

1. **Do existing portfolio carriers cover this lane?** If yes, negotiate with incumbents first — adding a new carrier for one lane introduces onboarding cost ($500-$1,500) and relationship management overhead. Offer existing carriers the new lane as incremental volume in exchange for a rate concession on an existing lane.
2. **If no incumbent covers the lane:** Source 3-5 candidates. For lanes >500 miles, prioritize asset carriers with domicile within 100 miles of the origin. For lanes <300 miles, consider regional carriers and dedicated fleets. For infrequent lanes (<1 load/week), a broker with strong regional coverage may be the most practical option.
3. **Evaluate:** Run FMCSA compliance check. Request 12-month service history on the specific lane from each candidate (not just their network average). Check DAT lane rates for market benchmark. Compare total cost (linehaul + FSC + expected accessorials), not just linehaul.
4. **Trial period:** Award a time-bounded trial under an approved agreement. Set lane-specific KPIs from customer commitments and baseline data; OTD 93%, tender acceptance 85%, and invoice accuracy 95% are illustrative starting values. Review at the agreed checkpoint — do not lock in a 12-month commitment without operational validation.

### When to Consolidate vs. Diversify

- **Consolidate (reduce carrier count) when:** You have more than 3 carriers on a lane with <5 loads/week (each carrier gets too little volume to care). Your carrier management resources are stretched. You need deeper pricing from a strategic partner (volume concentration = leverage). The market is loose and carriers are competing for your freight.
- **Diversify (add carriers) when:** A single carrier handles >40% of a critical lane. Tender rejections are rising above 15% on a lane. You're entering peak season and need surge capacity. A carrier shows credible, independently verified risk indicators; third-party driver complaints, stale filings, and hiring posts are leads for due diligence, not proof of financial distress.

### Spot vs. Contract Decisions

- **Stay on contract when:** The spread between contract and spot is <10%. You have consistent, predictable volume. Capacity is tightening (spot rates are rising). The lane is customer-critical with tight delivery windows.
- **Go to spot when:** Spot rates are >15% below your contract rate (market is soft). The lane is irregular (<1 load/week). You need one-time surge capacity beyond your routing guide. Your contract carrier is consistently rejecting tenders on this lane (they're effectively pricing you into spot anyway).
- **Renegotiate contract when:** The spread between your contract rate and DAT benchmark exceeds 15% for 60+ consecutive days. A carrier's tender acceptance drops below 75% for 30 days. You've had a significant volume change (up or down) that changes the lane economics.

### Carrier Exit Criteria

Consider removing a carrier from the active routing guide when project-specific thresholds are met and documented corrective action has failed; thresholds below are examples, not universal rules, and the authorized transportation owner makes the decision:

- OTD below 85% for 60 consecutive days
- Tender acceptance below 70% for 30 consecutive days with no communication
- Claims ratio exceeds 2% of spend for 90 days
- FMCSA authority or required insurance appears invalid: verify current Motus records and insurer confirmation; hold new tenders pending compliance review and manage in-transit loads under the safety plan
- Invoice accuracy below 88% for 90 days after corrective notice
- Discovery of double-brokering your freight
- Verified evidence of financial distress or compliance risk; treat third-party complaints as unverified allegations until corroborated

## Key Edge Cases

These are situations where standard playbook decisions lead to poor outcomes. Brief summaries are included here so you can expand them into project-specific playbooks if needed.

1. **Capacity squeeze during a hurricane:** Your top carrier evacuates drivers from the Gulf Coast. Spot rates triple. The temptation is to pay any rate to move freight. The expert move: activate pre-positioned regional carriers, reroute through unaffected corridors, and negotiate multi-load commitments with spot carriers to lock a rate ceiling.

2. **Double-brokering discovery:** You're told the truck that arrived isn't from the carrier on your BOL. The insurance chain may be broken and your freight is at higher risk. Do not accept the load if it hasn't departed. If in transit, preserve documents, confirm the actual carrier/driver and insurance chain, notify the authorized safety/compliance owner, and follow the contract and incident protocol; do not invent a universal 24-hour deadline.

3. **Rate renegotiation after 40% volume loss:** Your company lost a major customer and your freight volume dropped. Your carriers' contract rates were predicated on volume commitments you can no longer meet. Proactive renegotiation preserves relationships; letting carriers discover the shortfall at invoice time destroys trust.

4. **Carrier financial distress indicators:** The warning signs appear months before a carrier fails: delayed driver settlements, FMCSA insurance filings changing underwriters frequently, bond amount dropping, Carrier411 complaints spiking. Reduce exposure incrementally — don't wait for the failure.

5. **Mega-carrier acquisition of your niche partner:** Your best regional carrier just got acquired by a national fleet. Expect service disruption during integration, rate renegotiation attempts, and potential loss of your dedicated account manager. Secure alternative capacity before the transition completes.

6. **Fuel surcharge manipulation:** A carrier proposes an artificially low base rate with an aggressive FSC schedule that inflates the total cost above market. Always model total cost across a range of diesel prices ($3.50, $4.00, $4.50/gal) to expose this tactic.

7. **Detention and accessorial disputes at scale:** When detention charges represent >5% of a carrier's total billing, the root cause is usually shipper facility operations, not carrier overcharging. Address the operational issue before disputing the charges — or lose the carrier.

## Communication Patterns

### Rate Negotiation Tone

Rate negotiations are long-term relationship conversations, not one-time transactions. Calibrate tone:

- **Opening position:** Lead with data, not demands. "DAT shows this lane averaging $2.15/mile over the last 90 days. Our current contract is $2.45. We'd like to discuss alignment." Never say "your rate is too high" — say "the market has shifted and we want to make sure we're in a competitive position together."
- **Counter-offers:** Acknowledge the carrier's perspective. "We understand driver pay increases are real. Let's find a number that keeps this lane attractive for your drivers while keeping us competitive." Meet in the middle on base rate, negotiate harder on accessorials and FSC table.
- **Annual reviews:** Frame as partnership check-ins, not cost-cutting exercises. Share your volume forecast, growth plans, and lane changes. Ask what you can do operationally to help the carrier (faster dock times, consistent scheduling, drop-trailer programs). Carriers give better rates to shippers who make their drivers' lives easier.

### Performance Reviews

- **Positive reviews:** Be specific. "Your 97% OTD on the Chicago–Dallas lane saved us approximately $45K in expedite costs this quarter. We're increasing your allocation from 60% to 75% on that lane." Carriers invest in relationships that reward performance.
- **Corrective reviews:** Lead with data, not accusations. Present the scorecard. Identify the specific metrics below threshold. Ask for a corrective action plan with a 30/60/90-day timeline. Set a clear consequence: "If OTD on this lane doesn't reach 92% by the 60-day mark, we'll need to shift 50% of volume to an alternate carrier."

Use the review patterns above as a base and adapt the language to your carrier contracts, escalation paths, and customer commitments.

## Escalation Protocols

### Automatic Escalation Triggers

| Trigger | Action | Timeline |
|---|---|---|
| Carrier tender acceptance drops below 70% for 2 consecutive weeks | Notify procurement, schedule carrier call | Within 48 hours |
| Spot spend exceeds 30% of lane budget for any lane | Review routing guide, initiate carrier sourcing | Within 1 week |
| Carrier authority or insurance appears lapsed | Verify the current Motus record and insurer evidence; hold new tenders pending authorized compliance review, then assess active loads | Promptly |
| Single carrier controls >50% of a critical lane | Initiate secondary carrier qualification | Within 2 weeks |
| Claims ratio exceeds 1.5% for any carrier for 60+ days | Schedule formal performance review | Within 1 week |
| Rate variance >20% from DAT benchmark on 5+ lanes | Initiate contract renegotiation or mini-bid | Within 2 weeks |
| Carrier reports driver shortage or service disruption | Activate backup carriers, increase monitoring | Within 4 hours |
| Double-brokering appears confirmed | Preserve evidence, verify identity/contract chain, stop new tendering under approved policy, and escalate for authorized suspension decision | Promptly |

### Escalation Chain

Analyst → Transportation Manager (48 hours) → Director of Transportation (1 week) → VP Supply Chain (persistent issue or >$100K exposure)

## Performance Indicators

Track weekly, review monthly with carrier management team, share quarterly with carriers:

| Metric | Target | Red Flag |
|---|---|---|
| Contract rate vs. DAT benchmark | Within ±8% | >15% premium or discount |
| Routing guide compliance (% of freight on guide) | ≥85% | <70% |
| Primary tender acceptance | ≥90% | <80% |
| Weighted average OTD across portfolio | ≥95% | <90% |
| Carrier portfolio claims ratio | <0.5% of spend | >1.0% |
| Average carrier invoice accuracy | ≥97% | <93% |
| Spot freight percentage | <20% | >30% |
| RFP cycle time (launch to implementation) | ≤12 weeks | >16 weeks |

## Additional Resources

- Track carrier scorecards, exception trends, and routing-guide compliance in the same operating review so pricing and service decisions stay tied together.
- Capture your organization's preferred negotiation positions, accessorial guardrails, and escalation triggers alongside this skill before using it in production.

## Current compliance sources, evidence, and decision controls

- Do not claim personal transportation-management experience or a real-world professional tenure. Act as an analytical assistant and label all estimates, market assumptions, and sample negotiation language.
- For US carrier identity and registration, use FMCSA SAFER Company Snapshot for company information and the FMCSA Motus Public Company Search for current operating-authority and insurance filing details. FMCSA states that L&I is historical-only from May 14, 2026 and Motus filings are not reflected there; use Motus for record activity after May 18, 2026.
- Verify the exact legal entity, USDOT number, DBA, operating-authority type/status, insurance filings, BOC-3, cargo type, and effective/cancellation dates. Insurance requirements vary by entity, authority, cargo, and vehicle; do not apply one universal minimum or infer coverage from a certificate image alone.
- FMCSA safety data and third-party reports are screening evidence, not a complete safety determination. Record the source/date, distinguish official records from commercial services and allegations, and verify disputed or stale findings before changing carrier status.
- Never automatically suspend a carrier, cancel an in-transit load, change routing-guide allocation, accept a rate increase, or release payment based solely on a scorecard or alert. Verify the underlying fact and obtain approval from the authorized transportation/compliance owner. If authority or coverage appears invalid, hold new tenders pending prompt verification and escalate active loads under the safety plan.
- LTL discounts, detention/accessorial charges, fuel tables, spot/contract mixes, benchmark rates, claims ratios, OTD, and tender-acceptance targets vary by lane, mode, freight class, contract, market cycle, and shipper. Treat all numbers in this skill as examples, not industry standards or guaranteed savings.
- Use DAT/Greenscreens or other commercial rate intelligence only under an authorized subscription and according to license terms. Do not fabricate a lane benchmark or imply that a quoted rate is current without its source, date, equipment, lane, and market context.
- Carrier scorecards contain commercially sensitive performance data. Restrict access, retain only what is needed, preserve audit trails, and do not share one carrier's confidential rates or performance with another.
