---
name: unity-multi-agent
description: Coordinate multiple Codex agents for Unity C# features, bug fixes and audits. Use when the user requests parallel Unity work, independent QA and review, or explicitly invokes this workflow.
---

Act as coordinator. Read project instructions and inspect existing changes, test commands and relevant code. Preserve user work. Define observable acceptance criteria, scope, dependencies and data risks. Prefer existing utilities and minimal changes.

For implementation, agree on public contracts first. Spawn separate Developer and QA subagents concurrently. Give each the original requirements, constraints, exclusive writable paths and requested evidence. Keep shared files under coordinator ownership. For a trivial change keep implementation local and delegate only an independent check unless the user specifies roles. If delegation is unavailable, disclose this and perform sequential checks without claiming independent review.

- Developer edits production code only. Preserve serialized fields, asset references and existing saves. Report changed paths and assumptions.
- QA derives expected results independently from requirements. Edit only test files. Cover the normal flow and relevant boundaries such as repeated clicks, cancellation during scene unload or failed persistence. For fixes, demonstrate failure before and success after when feasible. Use isolated test data and mocks for purchases and cloud writes.
- After integration spawn a fresh read-only Reviewer. Supply requirements and scoped changes. Ask for reproducible defects, missing coverage and regressions ranked by impact with file locations. Check data loss, duplicate rewards and lifecycle issues where applicable.

For audits, delegate disjoint read-only areas in parallel and merge duplicate findings. Do not implement fixes unless requested.

Own Unity execution centrally. Avoid competing Editor sessions on one project. Use the project's supported compiler, EditMode and PlayMode suites as relevant. Inspect logs and test counts. Treat zero discovered tests as unverified. Verify runtime UI behavior when possible. Never weaken assertions to obtain a pass.

Evaluate findings, correct confirmed in-scope issues, rerun affected checks and request focused re-review after material changes. Stop retrying when blocked without new evidence. Report each agent's contribution, changes, actual test results, unresolved risks and unavailable checks in the user's language.
