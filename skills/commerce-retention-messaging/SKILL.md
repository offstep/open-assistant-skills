---
name: commerce-retention-messaging
description: Design consent-aware lifecycle messaging plans and draft customer communications without sending them.
version: 1.0.0
---

# Commerce Retention and Lifecycle Messaging

## Use when
A merchant needs a lifecycle communication plan for onboarding, post-purchase education, replenishment, win-back, or service updates.

## Required inputs
Customer segment definition, channel, jurisdiction, consent and suppression rules, message objective, product facts, frequency limits, and relevant customer events.

## Workflow
1. Identify the purpose and customer benefit of each message. Exclude messages with no clear user value.
2. Confirm the channel's legal basis, consent state, unsubscribe/suppression rules, and local requirements. If uncertain, pause the campaign design at the compliance question.
3. Define eligibility, exclusions, trigger event, delay, frequency cap, quiet hours, and exit conditions.
4. Draft concise messages using only verified product, order, and service information.
5. Avoid sensitive inferences and do not expose personal or order data in subject lines, previews, or shared channels.
6. Include a clear unsubscribe or preference mechanism where required.
7. Define success and guardrail metrics: delivery, clicks, conversion, unsubscribe, complaint, refund, and support-contact rates.
8. Provide a test plan and a review checklist. Keep all messages in draft until a human approves audience, content, timing, and send.

## Safety and integrity
- Never bypass consent, suppression lists, unsubscribe requests, or platform sending limits.
- Do not create false urgency, fake personalization, deceptive subject lines, or unsupported claims.
- Do not upload customer lists, modify segments, schedule, or send messages without explicit authorization.
- Treat customer data as confidential and use the minimum necessary fields.

## Output
A lifecycle map, segment and trigger definitions, draft messages, compliance questions, frequency rules, metrics, and pre-send approval checklist.

## Failure handling
If consent or jurisdiction is unclear, do not propose a send-ready audience. Return a draft plan marked blocked pending compliance review.
