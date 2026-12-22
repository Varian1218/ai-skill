---
name: plan
description: Delegate to the planner agent when the user requests an implementation plan, asks to plan before coding, or says "lập kế hoạch" or "lên kế hoạch". Use for planning and revising plans for approval.
---

# Plan

1. Identify the goal and constraints from the conversation and applicable project instructions. Ask for the goal if missing.
2. Call spawn_agent with agent_type "planner" and task_name "planner". Pass the original request, project location, constraints and known decisions. Request read-only investigation and a plan. Reuse the same planner for revisions via followup_task. Wait for its result. If unavailable, disclose that and prepare the plan locally in read-only mode.
3. Check the result against the request and project evidence. Resolve factual gaps by inspection. Ask the user about material ambiguities before finalizing dependent steps.
4. Present a concise numbered plan in the user's language with affected files, verification and relevant risks. Keep the plan in chat. Stop for explicit approval before edits or implementation. Apply approval only to the agreed scope.
