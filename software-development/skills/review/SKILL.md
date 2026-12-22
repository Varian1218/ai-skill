---
name: review
description: Review a scoped diff and independently verify behavior against the original requirements. Use for $review or requests to challenge a patch and verify it.
---

# Review

Main coordinates the review. Read project guidance and the original requirements. Honor an explicit diff or range. Otherwise reconstruct the latest logical change from the conversation and edit history. Inspect git status --short, git diff, git diff --cached and relevant untracked files. Preserve unrelated changes. State attribution uncertainty.

Main invokes the configured reviewer as reviewer with the requirements, scope, workspace, constraints and acceptance criteria. Use a fresh reviewer initially and reuse it for retests. Supply relevant paths without author reasoning. If the runtime exposes only the tester role, use that role with task name reviewer and this review brief. If delegation is unavailable, disclose local execution and do not claim independence.

The reviewer traces callers, persisted data and downstream behavior, challenges edge cases and checks existing guards. Run focused safe tests where feasible. Do not edit production code or launch another workflow. Coordinate Unity execution with Main. Test edits require approved scope.

Report findings by severity with file and line, trigger, expected and actual behavior, impact and smallest correction or regression test. Distinguish reproduced failures from code-based findings. Discard unrelated issues and style preferences. Report checks, coverage gaps and verdict. Approve when evidence supports it, request changes for substantiated blockers, or withhold judgment when critical evidence is missing.

Main verifies findings against source, routes fixes to the implementer and requests retests. Apply [Advisor rules](../advise/SKILL.md) for unresolved evidence-backed conflicts.
