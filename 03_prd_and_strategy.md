# Product Requirements Document: AI Workflow Copilot

## 1. Focus: Target Segment & Job-to-Be-Done
**Target Segment:** Customer Support Team Leads handling high-volume refund and escalation tickets.
**Core Job-to-Be-Done:** "When I process a refund or escalation, I want to see the AI's confidence level and the exact policy source it used, so I can approve the action in one click without manually re-reading the rulebook."

## 2. Sprint Scope (4 Weeks, 2 Engineers)
To solve the "Week-3 Trust Cliff," we are shipping exactly three features that directly address the root causes of churn (Trust collapses, Nobody knows when to check, Value comes too slowly).

| Feature | Problem Solved | Engineering Owner |
| :--- | :--- | :--- |
| **1. Inline Citations & Confidence Badge** | *Nobody knows when to check.* Every AI suggestion shows a confidence % and a clickable link to the exact policy paragraph. | AI Engineer |
| **2. One-Click Override with Audit Log** | *Trust collapses.* If the AI is wrong, the Lead can override it in one click. The system logs the reason, creating the "log of past actions" users requested. | Full-Stack Engineer |
| **3. 2-Minute "Day-1" Policy Ingestion** | *Value comes too slowly.* Instead of complex setup, the Lead simply pastes their PDF policy. The AI parses it and is ready for the first real ticket in < 2 minutes. | AI Engineer |

## 3. Anti-Roadmap (What We Cut and Why)
We deliberately cut these four attractive features to protect the 4-week timeline and stay focused on the core trust problem.

| Cut Feature | Reason for Cutting |
| :--- | :--- |
| **Full Auto-Approve for refunds under $50** | **Risk.** User research (R1, R2) explicitly requested audit logs and control. Blind automation accelerates the Week-3 churn. |
| **Custom No-Code Rule Builder** | **User Evidence.** R3 stated they would quit if setup "wasted more time than it saved." A drag-and-drop builder violates the < 2-minute Day-1 constraint. |
| **Predictive Escalation Routing** | **Effort.** Requires historical ticket data we won't have in Week 1. We must solve single-ticket trust before optimizing queue routing. |
| **Multi-Language Support** | **Effort.** Out of scope for a 2-engineer sprint. We are optimizing for the primary language of the policy documents first. |

## 4. AI Failure Matrix
How the product handles the 6 critical failure situations. Examples are adapted to the Customer Support Team Lead persona.

| Situation & Example | UX Pattern | Exact Microcopy | Fallback | Feedback Signal Captured |
| :--- | :--- | :--- | :--- | :--- |
| **Low confidence or unclear input**<br>*(e.g., The ticket text is half unreadable or missing a transaction ID)* | Inline warning banner with highlighted missing fields. | "I couldn't find the transaction ID. Please paste it below to proceed." | Prompt user to manually input the missing field. | `missing_data_rate` |
| **Sources conflict**<br>*(e.g., Two policy versions give different refund windows)* | Side-by-side comparison view with a "Resolve Conflict" toggle. | "Policy conflict detected: v1 says 48h, v2 says 72h. Which applies?" | Flag for Lead to manually select the correct policy. | `policy_conflict_rate` |
| **User overrides the AI**<br>*(e.g., The lead rejects the suggested escalation or refund amount)* | Modal pop-up requiring a brief reason before executing the override. | "Override recorded. Help us learn: why did you change this?" | Execute the user's manual input and log it to the audit trail. | `override_rate` |
| **High-stakes action that can't be undone**<br>*(e.g., Issuing a refund above $500, or approving a policy exception)* | Hard stop UI with a secondary approval gate. | "High-value action. Requires manager approval to proceed." | Route the ticket to the manager's approval queue. | `high_stakes_override_rate` |
| **Response slower than 8 seconds**<br>*(e.g., The AI is analyzing a 50-page vendor contract and the lead is waiting)* | Progress indicator with estimated time + "Notify me when done" option. | "This is a complex document. It will take about 45 seconds to analyze. We'll notify you when it's ready." | Allow the user to queue it and continue working on other tickets. | `slow_response_rate`, `time_to_first_token` |
| **Missing data**<br>*(e.g., The refund request lacks a transaction ID or order number)* | Inline form with highlighted missing fields. | "I need a transaction ID to process this refund. Please paste it here." | Pause the AI workflow and wait for user input. | `missing_data_rate` |
