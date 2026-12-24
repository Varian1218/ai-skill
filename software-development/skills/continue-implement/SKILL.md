---
name: continue-implement
description: Resume a multi-session feature from its PLAN.md and PROGRESS.md by sending each ready milestone through $plan. Use for $continue-implement with one feature directory path or @folder reference, or requests to continue a prepared feature.
---

# Continue-Implement

1. Read applicable AGENTS.md instructions. Accept one feature directory as the argument, for example `$continue-implement @docs/features/inventory`. Resolve the folder reference or plain path relative to the project root, accepting absolute paths too. Read `PLAN.md` and `PROGRESS.md` directly inside that folder. If the path is invalid or either file is missing, report the specific problem and stop. If no folder was supplied, find a unique matching feature under `docs/features`; ask if ambiguous. Inspect the working tree and relevant code before acting.
2. Reconcile progress with actual code and verification evidence. Preserve user changes and completed history. Treat a previously interrupted milestone as in progress and verify its state. Never assume a checked item is correct solely from its label.
3. Select the first unfinished milestone whose dependencies are satisfied. Send that milestone through [$plan](../plan/SKILL.md), passing its scope, acceptance criteria and relevant progress. `$plan` must obtain explicit approval if needed and then invoke `$implement`; do not call `$implement` directly from this skill. Reuse an approved plan only while it remains applicable. If approval is required or scope has changed, wait for approval before dependent edits.
4. After `$plan` and `$implement` return, record the milestone ID, changes, checks and results in `PROGRESS.md`. Mark completed only when acceptance criteria are met and verified. If blocked or checks fail, record the evidence and next action without marking completion.
5. Continue with the next ready milestone within the requested scope and available session time. If the user asks for one milestone, stop after it. Update progress after each milestone and before stopping. Summarize completed work, blockers and the next ready milestone.

Keep `PLAN.md` as the source of scope and `PROGRESS.md` as the record of execution. Record material design changes in the plan and obtain approval when required by the planning workflow. Do not silently expand scope or claim unrun checks passed.
