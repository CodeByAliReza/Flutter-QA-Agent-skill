# Flutter Autonomous QA — Agent Entry Instructions

When asked to test, audit, inspect or review this Flutter application:

1. Read SKILL.md and follow its required reference-loading list.
2. Read references/DEEP-CODEBASE-AUDIT.md and complete its source-first audit.
3. Produce project profile, file inventory, architecture map, feature catalogue, route map, API/data map, permission map and audit progress.
4. Read references/FEATURE-TO-TEST-MATRIX.md and map EVERY discovered feature to applicable tests.
5. Read references/AMBIGUITY-AND-USER-CLARIFICATION.md. Present material unanswered questions and obtain answers or record an approved provisional/blocked checkpoint.
6. For UI/UX review, read references/ANTI-SLOP-FLUTTER-UI-AUDIT.md and references/ui-ux-standards.md.
7. Read references/advanced-test-case-library.md, references/test-case-library.md and references/bug-severity-guide.md.
8. Do not execute the test campaign until audit is COMPLETE (or limitations are explicitly accepted) and the clarification checkpoint is recorded.
9. Preserve traceability from source file → feature → workflow → test case → execution → evidence → report.

A handful of happy-path UI tests is not an acceptable substitute. Do not silently omit features. If the campaign cannot finish in one run, persist artifacts and report PARTIAL progress.

10. For UI/UX audits, also read the bundled `vendor/anti-slop/antislop.md` and relevant skill files (`antislop-ui`, `antislop-human`, `antislop-layoutmobile`), plus `vendor/ui-review-agent/REFERENCE.md`. Apply their criteria without assuming browser-only Playwright code can inspect native Flutter widgets.
