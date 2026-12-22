---
name: implement
description: Use when explicitly asked for $implement or delegation to the Implementer agent.
---

# Implement

Confirm approval covers the plan and affected files before any edits. Main calls spawn_agent with agent_type "implementer" and task_name "implementer". Provide the request, workspace, approved steps, ownership, constraints, acceptance criteria and checks. Reuse the agent via followup_task for corrections. Inspect its diff and check results before reporting changes and limitations.

Apply [Advisor rules](../advise/SKILL.md) throughout. Only Main may spawn agents here. Children return requests to Main. If a required role is unavailable, report the blocker without silently substituting a model.
