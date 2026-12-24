---
name: implement
description: Use for $implement or explicit requests for the complete Advisor-assisted implementation workflow.
---

# Implement

Main coordinates directly. Do not launch another coordinator.
1. Confirm the approved plan applies to the request and affected files. If approval is missing or scope changed, stop and return to `$plan` for an updated plan and explicit approval. Reuse an already approved applicable plan.
2. Main calls spawn_agent with agent_type "implementer" and task_name "implementer". Provide the request, workspace, approved steps, ownership, constraints, acceptance criteria and checks. Reuse the same Implementer via followup_task for corrections.
3. Follow [review](../review/SKILL.md) independently against the original requirements. Return reproducible failures to the same Implementer and retest with the same Reviewer. Track failed fixes across rounds. Pause affected steps for unresolved blockers or changes requiring approval.
4. Main reviews the final diff and evidence against the original request. Report changes, checks, remaining risks and any unresolved decisions.

Apply [Advisor rules](../advise/SKILL.md) throughout. Only Main may spawn agents here. Children return requests to Main. If a required role is unavailable, report the blocker without silently substituting a model.
