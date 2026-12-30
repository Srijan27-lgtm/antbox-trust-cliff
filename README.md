# AntBox Product Intern Assignment: The Week-3 AI Trust Cliff

**Target Persona:** Customer Support Team Leads handling refunds and escalations.  
**Team Constraints:** 1 AI Engineer + 1 Full-Stack Engineer · 4-week sprint.  
**Status:** Complete. All Must-Haves (A–E) shipped.

## Project Structure

| File | Part | Description |
| :--- | :--- | :--- |
| [01_user_research.md](./01_user_research.md) | A · Real User Research | 3 in-depth written interviews with student-org/placement coordinators. Includes verbatim quotes and invalidated assumptions. |
| [02_competitive_teardown.md](./02_competitive_teardown.md) | B · Competitive Teardown | Friction analysis of ChatGPT and Gemini on realistic refund/escalation tasks. Includes real screenshots of trust-breaking moments. |
| [03_prd_and_strategy.md](./03_prd_and_strategy.md) | C · PRD & Strategy | 3-feature sprint scope, 4-item anti-roadmap, and the AI failure matrix for 4 critical situations. |
| [05_metrics_and_experiment.md](./05_metrics_and_experiment.md) | E · Metrics & Experiment | North Star, activation, retention, guardrail metrics, and the ship-or-kill rule for Shadow Mode → Assisted Review. |

## Live Prototype

**[AntBox Copilot Demo](https://antbox-trust-cliff-vrug3xkcyajwmiagpkxmkn.streamlit.app)**

The prototype is a Streamlit app demonstrating the 4 required flows:
1. **Day-1 Policy Ingestion:** Reaches first useful result in < 2 minutes.
2. **High-Confidence Case:** Shows inline citations and confidence score.
3. **Low-Confidence/Conflict Case:** Forces an override with a required reason.
4. **Audit Log:** Captures approvals and overrides to rebuild trust.

![Audit log after an approve and an override](assets/prototype_audit_log.png)

## Development Log

This project was built iteratively with a strict focus on real evidence over polish.
- **Part A:** Synthesized 3 real interviews to identify the "Week-3 Trust Cliff" drivers.
- **Part B:** Tested 2 real tools (ChatGPT, Gemini) to capture exact friction moments.
- **Part C:** Defined a sharp 3-feature scope and cut 4 attractive features based on effort, risk, and user evidence.
- **Part D:** Built and deployed a functional Streamlit prototype covering all required flows.
- **Part E:** Defined metrics with baselines and time windows, plus a strict ship-or-kill rule.
