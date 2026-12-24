---
name: develop
description: Implement scoped Unity production changes via the developer agent. Use for standalone Unity production work from an agreed plan. For a full feature with independent QA and review use $implement.
---

Read project guidance and inspect the requested scope and existing changes. Follow project planning and approval rules before edits. Reuse existing approval for the same scope.

Spawn a fresh `developer` subagent by role name with fork_turns="none". Use installed role defaults. Supply a self-contained brief with requirements, constraints, scope and evidence required. Leave Unity execution to the coordinator. If the role is unavailable, disclose this and use a fresh generic agent with the same brief. If delegation is unavailable, disclose local execution and do not claim independent verification.

Assign production paths only. Require minimal changes using existing APIs, preserving serialized fields, GUIDs, saves and unrelated work. Request changed paths, assumptions and risks. Inspect the resulting diff. When standalone, run relevant build and tests centrally and report actual results and gaps.

When coordinated by $implement, return evidence to the coordinator for integration and reporting. Do not start another workflow.
