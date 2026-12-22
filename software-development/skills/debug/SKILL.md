---
name: debug
description: Diagnose and fix reported software bugs and regressions using a failing regression test before the fix. Use for bug fixes, including "sua bug" requests. Skip new features, routine refactors, and review-only tasks.
---

Main delegates bug diagnosis and fixes to the configured debugger agent. The debugger follows the workflow below. Main handles any Advisor request under $advise.

1. Investigate before editing any code, including tests. Inspect existing code, logs, and inputs. Run existing checks or reproduce the issue without edits. Trace the symptom to the specific faulty decision or state and verify it against evidence. If evidence is insufficient, keep investigating or request the missing reproduction details. Never present a guess as the cause.
2. Before the first edit, send the user exactly three lines in their language, without a heading or blank lines.
   - What triggers the bug and what happens instead of the expected behavior.
   - Where the root cause lies and how it produces that symptom.
   - What observation confirms the cause.
3. Write a minimal deterministic regression test using project conventions. Assert the expected observable behavior. Run it against the unchanged implementation and verify that it fails for the reported reason. Resolve setup errors or an unexpected pass before proceeding. If evidence contradicts the diagnosis, revisit it and send a corrected three-line explanation before further edits.
4. Once the failure is confirmed, make the smallest fix addressing the cause. Rerun the same test unchanged, then relevant surrounding tests. Keep the regression test. Never weaken assertions or skip checks to obtain a pass.
5. Report the change, actual failing and passing results, and any remaining limitations. If blocked, state which step could not be verified and why. Do not proceed to a production fix without a confirmed failing test.
