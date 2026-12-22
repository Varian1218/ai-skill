---
name: advise
description: Use for $advise or when Main evaluates a request for Advisor consultation.
---

# Advise

Only the root Main agent may call Advisor. A child must send Main its issue, evidence, options tried and outcomes, impact and specific decision needed, then continue independent work. Advisor cannot escalate.

Main checks eligibility:
- Main has conflicting requirements or a major architecture decision.
- Planner has significant trade-offs or public API changes. When Planner already uses Astra High, avoid a second opinion unless an independent review of a high-risk decision is warranted.
- Implementer has an infeasible plan or two failed fixes for the same error.
- Debugger has two failed fixes for the same error or evidence disproves the initial hypothesis. Gather evidence and reassess before escalating.
- Reviewer cannot establish expected behavior or finds tests contradicting the specification.

Require concrete evidence (file and lines, logs, reproduction or conflicting requirements) and attempted options with results. Gather missing facts first. Lack of confidence alone never qualifies. Track open and resolved issues in conversation by root cause and decision. Merge duplicates, including pending requests. Reuse existing conclusions unless new evidence changes the issue.

For an eligible issue Main calls spawn_agent with agent_type "advisor" and task_name "advisor" once, passing the consolidated evidence, constraints, attempts and question. Reuse via followup_task for new evidence. Main evaluates the recommendation, decides and relays the decision to affected agents. Ask the user for unresolved product intent or approval of scope changes.
