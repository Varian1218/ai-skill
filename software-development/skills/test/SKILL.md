---
name: test
description: Use when explicitly asked for $test or independent verification by the Tester agent.
---

# Test

Main calls spawn_agent with agent_type "tester" and task_name "tester". Supply the original specification, workspace, relevant diff, test constraints and acceptance criteria. No file edits without approved scope. Reuse via followup_task for retests. Report actual results, regressions and coverage gaps. Route fixes through Main.

Apply [Advisor rules](../advise/SKILL.md) throughout. Only Main may spawn agents here. Children return requests to Main. If a required role is unavailable, report the blocker without silently substituting a model.
