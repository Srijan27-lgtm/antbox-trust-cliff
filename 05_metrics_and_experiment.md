# Metrics and the Ship-or-Kill Rule

## Baseline Anchor
The brief states 68% of beta teams stop using the tool by Week 3. That is the churn baseline every metric below is measured against. The pilot window is 4 weeks, matching the sprint.

## Metrics

| Type | Metric | Baseline (Today) | Target | Time Window |
| :--- | :--- | :--- | :--- | :--- |
| **North Star** | Share of tickets resolved without the lead opening the source policy doc | 0% (leads re-check everything) | 45% | Weekly, over 4-week pilot |
| **Activation** | New leads who finish Day-1 ingestion and close their first real ticket in < 2 min | 0% (no guided onboarding) | 70% | First session after signup |
| **Retention** | Week-3 retention (leads still active in Week 3) | 32% (100 − 68% churn) | 60% | 3 weeks post-signup |
| **Guardrail 1** | Override rate (% of AI suggestions the lead rejects) | Unknown, assumed high | < 15% | Weekly |
| **Guardrail 2** | Silent error rate (approved-but-wrong, caught by spot-audit) | Unknown | < 2% | Weekly, 20-ticket spot-audit |

## Ship-or-Kill Rule: Shadow Mode → Assisted Review

- **Metric:** High-confidence precision — of tickets the AI flags at ≥ 90% confidence, the share the lead approves without override *and* that pass the weekly spot-audit.
- **Threshold:** ≥ 92% precision.
- **Time window:** The first 200 tickets processed in Shadow Mode, within the first 2 weeks of the pilot.
- **Decision:** If precision holds ≥ 92% across those 200 tickets, promote to Assisted Review. If it lands below 92%, the tool stays in Shadow Mode and the confidence calibration is reworked — we do not promote on a smaller sample.

## Why This Kills the Cliff
Activation attacks "value comes too slowly", the North Star attacks "nobody knows when to check", and Week-3 retention is the direct counter to the 68% churn number. The two guardrails stop the "one confident mistake" failure: a rising override rate means the model is miscalibrated, and a silent error above 2% triggers an immediate rollback to Shadow Mode regardless of the other metrics.

## Staged Rollout Plan (Stretch)

We will not launch all features to all users at once. We use a staged rollout to contain the blast radius of AI errors.

### Stage 1: Shadow Mode (Weeks 1-2)
- **Hypothesis:** The AI can correctly identify the policy and suggest an action, but its confidence calibration is unknown.
- **Action:** The AI processes all incoming tickets in the background. Leads see the suggestion but must execute the action manually.
- **Sample-size logic:** We need a minimum of 200 tickets to reach statistical significance for our 92% precision threshold (margin of error ±5%). At ~15 tickets/day, this takes 2 weeks.

### Stage 2: Assisted Review (Weeks 3-4)
- **Hypothesis:** Once confidence calibration is proven in Shadow Mode, pre-filling the action will reduce handling time without increasing silent errors.
- **Action:** The AI pre-fills the refund/escalation form. The lead reviews and clicks "Approve" or "Override".
- **Sample-size logic:** 100 tickets processed. If the silent error rate remains < 2%, we proceed to Stage 3.

### Stage 3: Selective Auto-Approve (Week 5+)
- **Hypothesis:** For low-stakes, high-confidence tickets, human review is a bottleneck, not a safety net.
- **Action:** The AI automatically executes refunds under $20 if confidence is > 98%. All other tickets remain in Assisted Review.
- **Sample-size logic:** 500 auto-approved tickets. If the override rate for these auto-approved tickets exceeds 1%, we immediately revert to Stage 2.
