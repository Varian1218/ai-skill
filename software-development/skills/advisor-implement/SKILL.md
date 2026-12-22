---
name: advisor-implement
description: Use for $advisor-implement or explicit requests for the complete Advisor-assisted implementation workflow.
---

# Advisor-Implement

Main coordinates directly. Do not launch another coordinator.
1. Inspect project instructions and existing changes. Follow [plan](../plan/SKILL.md) with the configured planner. Present numbered steps, affected files and acceptance checks. Wait for explicit approval before edits. Reuse an already approved applicable plan.
2. Follow [implement](../implement/SKILL.md) for the approved scope.
3. Follow [review](../review/SKILL.md) independently against the original requirements. Return reproducible failures to the same Implementer and retest with the same Reviewer. Track failed fixes across rounds. Pause affected steps for unresolved blockers or changes requiring approval.
4. Main reviews the final diff and evidence against the original request. Report changes, checks, remaining risks and any unresolved decisions.

Apply [Advisor rules](../advise/SKILL.md) throughout. Only Main may spawn agents here. Children return requests to Main. If a required role is unavailable, report the blocker without silently substituting a model.
