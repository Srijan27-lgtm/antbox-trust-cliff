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
