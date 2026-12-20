---
name: review-last-diff
description: Use when asked to "review your last diff like a senior engineer who wants to reject it", challenge your latest patch, find merge blockers, or review lại thay đổi vừa làm.
---

# Review your last diff

Try to disprove the patch's correctness. Treat your earlier explanation and passing tests as claims to verify. Accept a sound patch without inventing objections. Review only unless asked to fix it.

## Establish scope

Honor an explicit diff or range first. Otherwise reconstruct your latest logical change from the conversation, edit history and available before/after snapshots. Check git status --short, git diff and git diff --cached, and read relevant untracked files. For a committed change inspect its actual commit range. Separate prior edits even within the same file. Never assume HEAD or the entire dirty tree is yours. If attribution remains unclear, state the reviewed subset and uncertainty. If no target can be identified, ask for the patch or range.

## Challenge the implementation

Compare the original request and repository rules with actual behavior. Trace changed paths through callers, persisted data and downstream consumers. Look for a concrete input or sequence that worked before and now fails, or a requirement the patch misses. Prioritize likely failure modes such as partial failure, retries, concurrent updates, lifecycle cleanup, compatibility and expensive hot paths.

Check each candidate against existing guards, invariants and tests. Run focused non-destructive checks when feasible. Verify that tests exercise the relevant failure and would detect a regression. Preserve all workspace edits. Discard disproven hypotheses, unrelated defects and style preferences.

## Report in the user's language

Lead with findings ordered by impact. For each give severity, a precise file and line, trigger, expected and actual behavior, consequence, and the smallest correction or regression test. Distinguish reproduced failures from code-based evidence. Keep unresolved questions separate.

End with scope, checks performed, material gaps and a verdict. Request changes for substantiated blockers. Approve when no blockers remain and coverage supports it. Withhold judgment if critical evidence is missing. If there are no findings, say so directly.
