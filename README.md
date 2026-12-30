# AntBox AI Workflow Copilot: The Week-3 Trust Cliff

**Target Persona:** Customer Support Team Leads handling refunds and escalations.  
**Team Constraints:** 1 AI Engineer + 1 Full-Stack Engineer · 4-week sprint.  
**Core Problem:** 68% of beta teams stop using the AI tool by Week 3 due to trust collapses, lack of visible basis, and slow time-to-value.

## Repository Map

| File | Part | Content |
| :--- | :--- | :--- |
| [01_user_research.md](./01_user_research.md) | A · User Research | 3 in-depth written interviews. Verbatim quotes, pain points, and 2 invalidated assumptions. |
| [02_competitive_teardown.md](./02_competitive_teardown.md) | B · Competitive Teardown | Friction analysis of 3 real tools (ChatGPT, Gemini, Notion AI) on realistic tasks. Includes screenshots of trust-breaking moments. |
| [03_prd_and_strategy.md](./03_prd_and_strategy.md) | C · PRD & Strategy | 3-feature sprint scope, 4-item anti-roadmap, and a 6-case AI failure matrix. |
| [05_metrics_and_experiment.md](./05_metrics_and_experiment.md) | E · Metrics & Experiment | North Star, activation, retention, guardrail metrics, ship-or-kill rule, and a 3-stage rollout plan. |

## Live Prototype

**[AntBox Copilot Demo](https://antbox-trust-cliff-vrug3xkcyajwmiagpkxmkn.streamlit.app)**

### Reviewer Guide (4 Required Flows)
To verify the prototype, navigate the sidebar and click through these flows in order:
1. **Day-1 Setup:** Paste policy text to reach the first useful result in < 2 minutes.
2. **High Confidence Ticket:** Review a 96% confidence denial with inline policy citations.
3. **Low Confidence / Override:** Handle a v1 vs v2 policy conflict. Type a reason to override the AI.
4. **Audit Log:** View the captured approvals and overrides, proving the correction updates the log.

![Audit log after an approve and an override](assets/prototype_audit_log.png)

## Evidence
All raw screenshots, survey summaries, and prototype captures are stored in the `/assets` directory.
