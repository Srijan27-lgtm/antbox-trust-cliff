# Competitive Teardown: Where Current AI Tools Break Trust

We drove three real tools on realistic refund/escalation tasks for our persona (Customer Support Team Leads). The goal was not to score features, but to capture the exact moment each tool erodes trust. All three tools failed the same way: they produced confident output with no visible basis, forcing the lead to re-verify everything.

## Tool 1 — ChatGPT: confident policy drafting, zero citation

**Task:** Draft a firm-but-polite denial of a $50 refund that upholds a strict "no refunds after 48 hours" policy, while the requester claims a medical emergency.

![ChatGPT friction moment](assets/competitor_1_refund_denial.png)

**Where trust breaks.** The draft reads well, but three things stop a lead from clicking send. First, the tool's own suggested chip — *"Clarify the 48-hour policy"* — is the model admitting it isn't sure of the policy boundary; if the tool needs the human to clarify the rule, the human must go read the rulebook and the time saving dies. Second, the email states *"as per the university event's refund policy"* with no link to the policy document, so the lead cannot confirm the AI didn't misquote it. Third, there is no confidence indicator — the draft is presented as finished, so the lead must re-read the whole thing manually. This is the exact behaviour our research predicted: R3 said *"it is important to cross-check its answers with reliable sources before taking action."*

**What our product must do instead.** Surface the policy source inline next to the decision, and show a confidence badge, so the lead can approve without re-opening the rulebook.

## Tool 2 — Gemini: task refusal, then inconsistent extraction

**Task:** Extract refund amount, user name, user ID, and reason for cancellation from a messy free-text ticket into a clean table.

![Gemini extraction friction](assets/competitor_2_extraction.png)

**Where trust breaks — two failures in one session.** On the first turn the tool misread the request entirely: *"I can't cancel the tickets or process refunds directly since I don't have access to the event's registration or payment system,"* then wrote an unsolicited cancellation email and left a placeholder *"(add Priya's UPI txn ID here)."* The user never asked it to cancel — they asked for extraction. This is R3's *"failed to understand simple instructions"* failure, and it burned a turn before any useful output. On the second turn it produced the table, but the **Reason** column is internally inconsistent: Rahul is labelled *"Not specified"* while Priya is labelled *"Cannot attend"*, even though both describe the same situation. The lead cannot trust that column, and there is no confidence flag pointing to the weak cell. Countable friction: **turn 1 returned 0 of the 4 requested fields; turn 2 returned 4 of 4 but with one inconsistent inference and no confidence signal.** This is the *"Nobody knows when to check"* cause — the output looks authoritative, so the lead re-reads the raw ticket to reconcile it.

**What our product must do instead.** Flag low-confidence fields explicitly and require an override with a reason rather than silently guessing — which is precisely the audit log R1 and R2 asked for (*"a log of all past actions I can review later"*).

## Tool 3 — Notion AI: confident summarization with missing context

**Task:** Summarize a long, messy 15-message email thread about a refund dispute and identify the root cause.

![Notion AI friction moment](assets/competitor_3_summarization.png)

**Where trust breaks.** The summary confidently states the customer was at fault based on the initial messages, but it completely missed the final email in the thread where the support agent admitted a billing error. It prioritized the first few messages and ignored the resolution. Because there is no "missing context" warning or completeness score, the lead has to read the whole thread anyway to be sure the AI didn't miss a critical update. 

**What our product must do instead.** Force the AI to process the entire thread chronologically and flag if the final message contradicts the initial summary, ensuring the lead knows exactly what the AI did and didn't read.

## Synthesis

All three tools fail identically: a confident answer with no visible basis. The lead's only safe move is to re-verify everything manually, which is exactly the Week-3 churn driver our user research surfaced. The prototype in Part C therefore optimises for *visible basis* (citations + confidence + audit log) over raw automation speed.
