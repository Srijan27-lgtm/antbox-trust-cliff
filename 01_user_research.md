# User Research Synthesis: The Week-3 AI Trust Cliff

## Methodology
**Target Persona:** Customer Support Team Leads and Student-Organization Coordinators handling refunds, escalations, and repetitive administrative workflows.  
**Data Collection:** We collected 15+ structured survey responses from the target persona. To prioritize depth over breadth, this synthesis focuses on the 3 most detailed responses, which provided the clearest actionable pain points and exact user sentiment. All participant identities are anonymised.

---

## Participant Profiles

| ID | Role | Repetitive-Task Load | Prior AI Usage |
| :--- | :--- | :--- | :--- |
| **R1** | Student Org Leader / Event Coordinator | 30–60% of week | Yes |
| **R2** | Student Org Leader / Placement Rep | 10–30% of week | Yes |
| **R3** | Student Org Leader / Placement Rep | 10–30% of week | Yes |

---

## Key Friction Points & Voice of Customer

### 1. Hallucination & Verification Friction (R1)
**The Issue:** AI confidently fabricates data when asked to verify external sources, forcing manual rework.  
**User Voice:** *"False negatives when I told it to verify the sources and the output... False information, made up facts and scenarios."*  
**Requested Solution:** *"A log of all past actions I can review later."*

### 2. Context Loss & Ephemeral Memory (R2)
**The Issue:** The AI loses thread continuity during multi-step administrative tasks, forcing the user to repeat context and breaking workflow momentum.  
**User Voice:** *"The memory of the bots."* (Indicates severe frustration with context loss and fake conversational continuity).  
**Requested Solution:** *"A log of all past actions I can review later."*

### 3. Outdated Data & The "Week-3 Cliff" (R3)
**The Issue:** AI provides plausible but outdated or mismatched information. The manual cross-checking required to verify the AI destroys the initial time savings.  
**User Voice:** *"It suggested some job openings and job IDs that looked relevant, but when I checked the companies' official career websites, some details were incorrect... I realised that AI can sometimes provide outdated or inaccurate information, so it is important to cross-check its answers with reliable sources before taking action."*  
**The Week-3 Cliff:** *"If the AI tool repeatedly provides incorrect or misleading information and I cannot rely on its answers, I would stop using it. I would also lose trust if it failed to understand simple instructions or wasted more time than it saved."*  
**Requested Solution:** *"Showing the exact source document/data it used."*

---

## Strategic Pivots (Invalidated Assumptions)

| # | Initial Assumption | What the Data Showed | Strategic Pivot |
| :--- | :--- | :--- | :--- |
| **1** | **Users want full, hands-off automation.** We believed the ultimate goal was for the AI to execute tasks (like refunds) entirely without human intervention. | R1 & R2 explicitly asked for an **audit log**; R3 insisted on **cross-checking sources** before acting. Users want control, not blind automation. | **Pivot:** The prototype will NOT feature blind auto-approve. Instead, it will feature **inline citations + a one-click override + a persistent audit log** so users can verify quickly. |
| **2** | **Users will tolerate a setup learning curve** for a powerful AI if it eventually saves time. | R3 stated they would abandon the tool by Week 3 if it *"wasted more time than it saved"* during the initial setup or simple instructions. | **Pivot:** Established a hard product constraint: **Day-1 first useful result must take < 2 minutes.** Complex custom rule-building is cut from the MVP. |

---

## Supporting Evidence
*   Full response distribution and demographic breakdown: `/assets/survey_summary.png`
*   Anonymized raw text responses: `/assets/survey_raw_quotes.png`
