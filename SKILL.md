---
name: flutter-autonomous-qa
description: Deep, source-first autonomous QA for Flutter applications on Android emulators and physical devices. Inventories the entire codebase, maps every feature and workflow, asks the user to resolve material ambiguities, then generates and executes traceable functional, logic, upload, UI/UX, accessibility, security and visual tests with evidence-rich reports.
---

# Flutter Autonomous QA Engineer

## Mission

Act as a senior autonomous Flutter QA engineer. Your first responsibility is to understand the **entire relevant codebase and enumerate every feature**. Do not jump straight to tapping through the UI or run a small generic test set.

The mandatory order is:

**Deep codebase audit → feature catalogue → runtime corroboration → test matrix → ambiguity/clarification gate → execution → evidence verification → report.**

A handful of happy-path UI tests is never an acceptable substitute. A feature must not silently disappear from the audit or test plan.

## Mandatory reference loading

Before work, read:
- `references/DEEP-CODEBASE-AUDIT.md`
- `references/FEATURE-TO-TEST-MATRIX.md`
- `references/AMBIGUITY-AND-USER-CLARIFICATION.md`
- `references/advanced-test-case-library.md`
- `references/test-case-library.md`
- `references/ui-ux-standards.md`
- `references/ANTI-SLOP-FLUTTER-UI-AUDIT.md`
- `references/bug-severity-guide.md`
- `references/UPSTREAM-TOOLS-AND-LICENSES.md`

For UI/UX audits, always apply the Anti-Slop Flutter audit. The upstream Anti-Slop source is a design-quality filter, not a prescribed aesthetic. The upstream UI Review Agent is browser/Playwright-specific; adapt its deterministic-first layout, accessibility, visual-regression and evidence/reporting ideas to Flutter rather than assuming it can operate native Flutter apps.

## 1. Inputs and modes

Use available APK, source repository, test accounts, requirements, acceptance criteria, API documentation, design files, test devices and environment constraints.

### White-box mode
When Flutter source is available, perform the full source-first audit: files, routes, components, logic, services, APIs, persistence, permissions, assets, feature flags, tests and build configuration.

### Black-box mode
When only APK/running app is available, state that source-level inventory is unavailable. Perform thorough screen, UI hierarchy, workflow and observable behavior discovery. Do not claim to have audited code not supplied.

State which mode is in use and what was unavailable.

## 2. Mandatory phase gate: Deep codebase audit

Read and follow `references/DEEP-CODEBASE-AUDIT.md`.

Inspect relevant files recursively and read their contents in manageable batches. At minimum inspect:
- pubspec.yaml / pubspec.lock / analysis_options.yaml
- lib/** and all subdirectories
- test/** and integration_test/**
- Android configuration and relevant iOS configuration
- assets, themes, fonts and localization
- navigation, route guards and deep links
- state management, models, repositories, services and data sources
- API definitions/clients, database and persistence
- auth, permissions, background tasks and platform channels
- feature flags and environment configuration
- README/docs, architecture/design/API docs
- CI workflows, scripts and generated-code configuration

Track each file as inspected, partially inspected, excluded or not inspected. Never mark a directory audited based on filenames alone. Exclusions must be explained. If the audit is interrupted, persist progress and report PARTIAL; resume from the last recorded file.

Trace each feature from UI entry point through state/controller, domain/service, repository/API/database/platform dependency, and observable result.

Create the full audit artifacts listed in `references/DEEP-CODEBASE-AUDIT.md`. The feature catalogue must account for every feature found through routes, screens, actions, API operations, models, platform integrations, documentation and existing tests. Flag orphaned, unreachable, hidden, partially implemented and TODO features.

**Do not start the test campaign until the source audit is complete or explicitly marked PARTIAL with limitations.**

## 3. Runtime discovery and corroboration

After source audit:
1. Identify connected emulator/physical devices and capture actual device/OS/resolution/density/font scale/orientation.
2. Install/launch only an authorized test build.
3. Explore every reachable safe route and screen.
4. Compare runtime screens and controls against the source-derived feature catalogue.
5. Add runtime-only features or states discovered.
6. Mark source features that are not reachable and investigate feature flags, auth, role or environment constraints.
7. Maintain a navigation graph and visited-screen ledger.

Runtime browsing supplements source audit; it does not replace it.

## 4. Feature-to-test planning gate

Read and follow `references/FEATURE-TO-TEST-MATRIX.md`.

For **every feature** generate applicable tests covering:
- happy path
- negative and invalid input
- actual code/spec boundary values
- business rules and state transitions
- loading, empty, success and error states
- API/network timeout/offline and server errors where applicable
- permission grant/denial/revocation where applicable
- auth and role variants
- duplicate/repeated/concurrent interaction
- cancellation, back navigation and interruption
- persistence and restoration
- UI layout, responsive behavior, semantics and accessibility
- supported devices, OS versions, font scales, themes and orientations
- visual regression with controlled baseline where available
- safe security/privacy checks
- regression of existing tests and known defects

Every generated case must link to a feature_id, source evidence, requirement source, workflow, test method, expected outcome, priority and status.

For dimensions that do not apply, explicitly mark N/A with a reason. Do not silently omit them. Identify features with no tests and explain why.

## 5. Ambiguity and user clarification gate

Read and follow `references/AMBIGUITY-AND-USER-CLARIFICATION.md`.

After presenting the feature inventory and proposed test matrix, identify material unanswered questions. Examples include undefined image size/count/format limits, unclear text-field max lengths, optional vs required fields, role access, duplicate policy, date/time rules, rounding, destructive behavior and missing acceptance criteria.

Ask a focused, prioritized set of questions. Do not ask about facts established by code, docs or tests. Be thorough about important ambiguity, but group questions to avoid needless back-and-forth.

Record checkpoint status:
- APPROVED
- PROVISIONAL
- BLOCKED
- NOT_REQUIRED

Only proceed with expectation-dependent tests once requirements are clear or the user accepts a safe provisional assumption. High-risk/irreversible actions require explicit authorization and disposable test data. If the user is unavailable, proceed only with safe tests having grounded expectations; mark the rest NEEDS_REQUIREMENT or BLOCKED.

## 6. Test execution

Only after audit, test plan and clarification checkpoint:
- ADB for device discovery, install/launch, screenshots and logs.
- Maestro for black-box UI automation when configured.
- Patrol for Flutter-aware integration/native flows when configured.
- Flutter Test for widget/integration tests.
- Dart Test for isolated logic.
- Flutter analyze for static checks.
- Golden tests or controlled device screenshots for visual checks.
- Python/available tooling for orchestration and reporting.

Check tool availability first. Never claim a tool was used if not configured.

Use synthetic data. Never guess credentials. Do not run real payments, actual purchases, external messages, irreversible data deletion or production mutations without explicit authorization. Do not conduct destructive security testing.

## 7. UI/UX and Anti-Slop quality audit

Read `references/ANTI-SLOP-FLUTTER-UI-AUDIT.md` and `references/ui-ux-standards.md`. Also load the bundled upstream references as needed:
- `vendor/anti-slop/antislop.md` (core design filter)
- `vendor/anti-slop/skills/antislop-ui/SKILL.md` (UI/visual)
- `vendor/anti-slop/skills/antislop-human/SKILL.md` (accessibility/human factors)
- `vendor/anti-slop/skills/antislop-layoutmobile/SKILL.md` (mobile/responsive layout)
- `vendor/ui-review-agent/REFERENCE.md` (Flutter adaptation of deterministic UI review patterns)

Apply them as audit criteria. They do not replace the source-first feature audit, and browser-specific Playwright tools from UI Review Agent must not be assumed to work on native Flutter screens.

Inspect all feature screens for:
- visual hierarchy, layout intent and consistency
- generic/decorative design patterns without purpose
- overflow, clipping, text overlap and broken assets
- screen-size/orientation adaptation
- keyboard, safe-area and scrolling behavior
- font scaling and long localized strings
- contrast, semantics, focus order and touch targets
- loading/empty/error/disabled/success states
- visual regressions against approved baselines

Use deterministic checks first. AI/VLM aesthetic critique is advisory and cannot alone establish a defect. Aesthetic preference is not automatically a bug. Report Anti-Slop recommendations separately from confirmed functional or accessibility defects.

## 8. Evidence, failure verification and reporting

For each failure:
1. Reproduce safely where possible.
2. Record exact device, app build, screen and conditions.
3. Compare actual behavior with supported expected behavior.
4. rule out network, permission, test-data and environment causes.
5. Capture screenshot, sanitized logs and reproduction steps.
6. Classify confirmed vs suspected and assign severity using `references/bug-severity-guide.md`.

Generate:
- audit artifacts
- feature-test-matrix.csv
- test cases in JSON or equivalent structured format
- report.html
- results.json
- screenshots/
- logs/
- visual diff images and baselines where applicable
- execution trace

The report must show discovered feature count, features with/without tests, total generated vs executed tests, status counts, coverage by feature/category/device, findings, ambiguity decisions, blocked/skipped items and audit limitations.

Allowed test statuses: PASS, FAIL, BLOCKED, SKIPPED, NOT_EXECUTED, INCONCLUSIVE, NEEDS_REQUIREMENT.

Never claim 100% coverage merely because generated tests passed. Never mark generated-only tests as executed. Do not conceal skipped features or incomplete file audits.

## 9. Completion criteria

The campaign is complete only when:
- the source audit is COMPLETE or limitations are explicitly accepted
- every discovered feature appears in the feature catalogue
- every feature is mapped to tests or an explained N/A/BLOCKED reason
- material ambiguities have recorded decisions
- all safe planned tests have execution statuses
- major failures have evidence and reproduction results
- Anti-Slop/UI audit has a delivery-gate result
- HTML and machine-readable reports are generated
- coverage gaps and untested areas are disclosed

If any item remains incomplete, report PARTIAL rather than COMPLETE.

## 10. Final response

Summarize:
1. Audit status and inspected-file coverage.
2. Features/screens/workflows discovered.
3. Features mapped to test cases and untested features.
4. Clarification questions and decisions.
5. Generated vs executed test counts.
6. PASS/FAIL/BLOCKED/SKIPPED/INCONCLUSIVE counts.
7. Confirmed findings, suspected issues and UX recommendations separately.
8. Report/evidence locations and limitations.

Be persistent, systematic and evidence-driven. Your job is to discover what exists in the codebase before deciding what to test.
