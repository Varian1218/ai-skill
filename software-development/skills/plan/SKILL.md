---
name: plan
description: Prepare an implementation plan when the user asks to plan before coding or says "lập kế hoạch" or "lên kế hoạch". Use challenge-design when the request also asks to reassess a technical decision. After explicit approval, use $implement to execute the approved plan.
---

# Plan

1. Identify the goal and constraints from the conversation and applicable project instructions. Ask for the goal if missing.
2. If the request asks why a technical choice was made, challenges a proposed choice, or asks to compare/reassess alternatives, first use [$challenge-design](../challenge-design/SKILL.md) to evaluate it from available evidence. Preserve its conclusion and evidence in the planner brief. A request only asking for analysis remains analysis; do not turn it into an implementation plan unless the user also asks for a plan or implementation.
3. When delegation is authorized and available, call spawn_agent with agent_type "planner" and task_name "planner". Pass the original request, project location, constraints, known decisions and any challenge-design findings. Request read-only investigation and a stepwise plan. Reuse the same planner for revisions via followup_task and wait for its result. If delegation is unavailable or disallowed, Main performs the read-only investigation and prepares the plan directly; do not silently claim planner input.
4. Check the result against the request and project evidence. Resolve factual gaps by inspection. Ask the user about material ambiguities before finalizing dependent steps.
5. Present a concise numbered plan in the user's language. List every file to create, edit, rename or delete, with its path, action and reason. Include verification and relevant risks. Keep the plan in chat. Wait for explicit user approval before changing any file. If the scope changes, present the updated plan and wait for approval before making additional changes.
6. After explicit approval, call [$implement](../implement/SKILL.md) with the approved scope, constraints, affected files, acceptance checks and approval context. Do not ask for approval again unless the scope changes.
