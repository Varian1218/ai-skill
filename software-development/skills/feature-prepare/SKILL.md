---
name: feature-prepare
description: Prepare a persistent high-level plan and progress tracker for a large feature spanning sessions. Use for $feature-prepare followed by a feature request, before implementation begins.
---

# Prepare a multi-session feature

1. Read applicable AGENTS.md instructions, inspect the working tree and relevant code, tests and existing plans. Identify goals, scope, constraints and uncertainties. Ask about missing product decisions that materially affect the plan.
2. Follow the planning workflow in [plan](../plan/SKILL.md). Keep implementation read-only. Plan milestones that can be verified independently, with stable IDs (M01, M02, ...), dependencies, acceptance criteria and focused checks. Resolve high-cost decisions early; leave later implementation details open where evidence is missing.
3. Present the plan for approval as required by the planning workflow. Once approved, create `docs/features/<feature-slug>/PLAN.md` and `PROGRESS.md` unless the project or user specifies another location. Use a short unique slug. If files already exist, inspect them and preserve history; ask before replacing an unrelated plan.
4. In PLAN.md record the goal, scope and non-goals, relevant design decisions, risks, ordered milestones and their acceptance criteria. Mark the approved revision or date. In PROGRESS.md record the plan path, each milestone ID and initial status (pending), verification evidence, blockers and next milestone. Do not mark work done without evidence.
5. Report the paths and the first ready milestone. Do not implement the feature in this skill.

If approval is pending, keep the draft in chat and write the files after approval. If the user explicitly requests a draft without approval, label it unapproved and do not authorize implementation.
