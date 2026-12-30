# AntBox AI Workflow Copilot: The Week-3 Trust Cliff

**Target Persona:** Customer Support Team Leads handling refunds and escalations.
**Team Constraints:** 1 AI Engineer + 1 Full-Stack Engineer · 4-week sprint.
**Core Problem:** 68% of beta teams stop using the tool by Week 3 — trust collapses on one confident mistake, nobody knows when to check, and value arrives too slowly.

## Repository Map

| File | Part | Content |
| :--- | :--- | :--- |
| [01_user_research.md](./01_user_research.md) | A · User Research | 3 in-depth written interviews. Verbatim quotes (raw, typos included), pain points, and 2 invalidated assumptions. |
| [02_competitive_teardown.md](./02_competitive_teardown.md) | B · Competitive Teardown | Friction analysis of 3 real tools (ChatGPT, Gemini, Notion AI) on realistic tasks, with screenshots of the exact trust-breaking moment. |
| [03_prd_and_strategy.md](./03_prd_and_strategy.md) | C · PRD & Strategy | 3-feature sprint scope, 4-item anti-roadmap, and a 6-case AI failure matrix. |
| [05_metrics_and_experiment.md](./05_metrics_and_experiment.md) | E · Metrics & Experiment | North Star, activation, retention, 2 guardrails, the ship-or-kill rule, and a 3-stage rollout plan. |

## Live Prototype

**[AntBox Copilot Demo](https://antbox-trust-cliff-vrug3xkcyajwmiagpkxmkn.streamlit.app)**

### Reviewer Guide — click through in this order
1. **Day-1 Setup** — paste policy text; first useful result in under 2 minutes.
2. **High-Confidence Ticket** — 96% denial with the policy source cited inline.
3. **Low-Confidence / Override** — a v1-vs-v2 conflict that forces a typed reason to override.
4. **Audit Log** — approvals and overrides appear here, proving the correction updates the log.

> Heads up: the audit log is session-scoped, so a fresh incognito tab opens empty on purpose. Run flows 2 and 3 first, then open flow 4 and watch the rows populate live. A static capture of a populated log is below.

![Audit log after approvals and overrides](assets/prototype_audit_log.png)

## Scope Decision

`04_usability_and_iteration.md` was deliberately not built. With a fixed 4-week / 2-engineer budget I chose the three stretch items that reinforce the core trust thesis — a third competitor, two extra failure cases, and the staged rollout — over a usability round. The anti-roadmap in `03` covers the *product* cuts (auto-approve, rule builder, routing, multi-language); this paragraph covers the *process* cut. Both are trade-offs I can defend live.

## Evidence

All screenshots — competitor friction captures and prototype states — live in [`/assets`](./assets).
