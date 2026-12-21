---
name: implement-feature
description: Implement a Unity C# feature with parallel development, independent QA and review. Use when asked to implement a Unity feature, coordinate Unity fixes or audits, set up the bundled agents using setup-agents, or explicitly invoke this workflow.
---

## One-time setup

Only when explicitly asked to install or configure the bundled agents (including "setup-agents"), run this setup instead of the feature workflow. Resolve the target project root from the user's workspace, never from the plugin cache. If ambiguous, ask. Copy only the three TOML files listed below from this skill's agents/ directory to the project's .codex/agents/. Create missing directories, skip identical files, and report conflicting names or symlinks without overwriting them. Verify copied bytes and report each status. If resources are missing, report that and stop. Open a new Codex session in the trusted project to discover the roles. Do not change global settings.

## Coordination

Act as coordinator. Read project instructions and inspect existing changes, test commands and relevant code. Preserve user work. Define observable acceptance criteria, scope, dependencies and data risks. Prefer existing utilities and minimal changes.

## Custom agents

- Developer uses `developer` from [developer.toml](agents/developer.toml).
- QA uses `qa` from [qa.toml](agents/qa.toml).
- Reviewer uses `reviewer` from [reviewer.toml](agents/reviewer.toml).

Keep the current coordinator settings (recommended gpt-6.3-astra, medium). Request each installed matching role by name. Use the TOML files as the source of model, model_reasoning_effort and role instructions. Avoid conflicting local definitions. If a role is missing, unsupported or conflicts with an explicit user override, delegate to a generic agent with the corresponding brief and allowed model and effort, honoring user choices. If overrides are unavailable, inherit session settings. Disclose fallbacks and distinguish requested settings from verified ones. Use fresh contexts and self-contained briefs.

## Workflow

For implementation, agree on public contracts first. Spawn separate Developer and QA subagents concurrently. Give each the original requirements, constraints, exclusive writable paths and requested evidence. Keep shared files under coordinator ownership. For a trivial change keep implementation local and delegate only an independent check unless the user specifies roles. If delegation is unavailable, disclose this and perform sequential checks without claiming independent review.

- Developer edits production code only. Preserve serialized fields, asset references and existing saves. Report changed paths and assumptions.
- QA derives expected results independently from requirements. Edit only test files. Cover the normal flow and relevant boundaries such as repeated clicks, cancellation during scene unload or failed persistence. For fixes, demonstrate failure before and success after when feasible. Use isolated test data and mocks for purchases and cloud writes.
- After integration spawn a fresh read-only Reviewer. Supply requirements and scoped changes. Ask for reproducible defects, missing coverage and regressions ranked by impact with file locations. Check data loss, duplicate rewards and lifecycle issues where applicable.

For audits, delegate disjoint read-only areas in parallel and merge duplicate findings. Do not implement fixes unless requested.

Own Unity execution centrally. Avoid competing Editor sessions on one project. Use the project's supported compiler, EditMode and PlayMode suites as relevant. Inspect logs and test counts. Treat zero discovered tests as unverified. Verify runtime UI behavior when possible. Never weaken assertions to obtain a pass.

Evaluate findings, correct confirmed in-scope issues, rerun affected checks and request focused re-review after material changes. Stop retrying when blocked without new evidence. Report each agent's contribution, changes, actual test results, unresolved risks and unavailable checks in the user's language.
