# Flutter Autonomous QA Agent

**Your Flutter codebase deserves more than a handful of happy-path tests.**

Flutter Autonomous QA is a reusable, AI-agent skill and starter toolkit designed to make testing systematic, source-aware, traceable and evidence-driven. Its defining rule is simple:

> **Understand the entire codebase. Map every feature. Resolve ambiguity. Then test.**

It is built for Flutter applications running on Android emulators and physical Android devices, with separate black-box and white-box operating modes.

## The non-negotiable workflow

```mermaid
flowchart TD
  A["Receive Flutter repository / APK"] --> B["Deep source-code audit"]
  B --> C["File inventory + architecture map"]
  C --> D["Complete feature catalogue"]
  D --> E["Runtime screen and workflow discovery"]
  E --> F["Feature-to-test traceability matrix"]
  F --> G["Identify ambiguities"]
  G --> H{"Clarifications resolved?"}
  H -- "No: ask user / mark blocked" --> G
  H -- "Yes / approved provisional scope" --> I["Generate full test campaign"]
  I --> J["Execute tests safely"]
  J --> K["Reproduce and verify findings"]
  K --> L["Evidence-rich HTML + JSON report"]
```

**The agent must not jump directly into UI clicking.** It first inventories the codebase, traces each feature through its implementation and dependencies, and records what it has and has not inspected. Every discovered feature must appear in the feature catalogue and feature-to-test matrix—even when a test is blocked or not applicable.

## What it audits

| Area | What gets mapped |
|---|---|
| Codebase | Source files, configs, assets, tests and generated-code references |
| Architecture | Startup, dependency injection, state management and app layers |
| Navigation | Routes, guards, deep links, screens and navigation paths |
| Features | User actions, forms, workflows, hidden and partial features |
| Data/backend | Models, repositories, services, endpoints and persistence |
| Platform | Permissions, camera/media, location, notifications and channels |
| Quality | Existing tests, TODOs, missing wiring and orphaned code |

## What it tests

- **Functional:** buttons, navigation, forms, authentication, search and workflows.
- **Business logic:** calculations, boundaries, duplicate actions, state transitions and data consistency.
- **Validation:** required fields, min/max lengths, malformed input, Unicode and paste behavior.
- **Uploads:** file types, actual file content where possible, size, dimensions, count, permissions, cancellation, retry and interruption.
- **UI:** overflow, clipping, overlap, spacing, typography, image crop, safe areas, keyboard and responsive layouts.
- **UX:** loading, success/error feedback, empty states, recovery, discoverability and consistency.
- **Accessibility:** semantics, labels, contrast, touch targets, focus order and text scaling.
- **Network/API:** offline, timeout, server errors, retries and duplicate requests.
- **Visual regression:** controlled screenshot baselines and differences.
- **Security/privacy:** safe permission, session and sensitive-data checks within authorized scope.

The agent does not invent limits or requirements. If the codebase does not establish an image-size limit, text-field length, duplicate policy or business rule, it asks the user and records the answer.

## The built-in quality references

| Reference | Purpose |
|---|---|
| `DEEP-CODEBASE-AUDIT.md` | Mandatory source-first audit and completeness gate |
| `FEATURE-TO-TEST-MATRIX.md` | Feature-level test traceability |
| `AMBIGUITY-AND-USER-CLARIFICATION.md` | Questions and approval checkpoint |
| `advanced-test-case-library.md` | Upload, form, UI, UX, logic and accessibility scenarios |
| `test-case-library.md` | Test design techniques and schema |
| `ui-ux-standards.md` | UI/UX and accessibility review |
| `ANTI-SLOP-FLUTTER-UI-AUDIT.md` | Purpose-led design quality and Flutter visual checks |
| `bug-severity-guide.md` | Severity, priority and finding format |
| `UPSTREAM-TOOLS-AND-LICENSES.md` | Attribution and integration notes |

### Anti-Slop design review

This skill adapts the design-quality principles of [Anti-Slop](https://github.com/miqdadbadjuber/anti-slop): a filter against generic, purposeless interface patterns—not a prescribed aesthetic. The Flutter adaptation checks intentionality, functional completeness, content-driven composition, resilience and evidence.

### UI Review Agent-inspired deterministic UI checks

This skill also adapts useful patterns from [UI Review Agent](https://github.com/MartinCastroAlvarez/ui-review-agent): deterministic layout checks first, accessibility review, controlled screenshot comparisons, optional AI visual critique and evidence-rich reports.

**Important distinction:** UI Review Agent is a browser/Playwright web UI reviewer. It is not a Flutter-native device runner. Its techniques are adapted to Flutter using Flutter layout diagnostics, Semantics/accessibility testing, Android device screenshots, golden tests and ADB/Maestro/Patrol.

See `references/UPSTREAM-TOOLS-AND-LICENSES.md` for attribution and reuse notes.

## Architecture and tools

| Tool | Role |
|---|---|
| ADB | Android device discovery, install/launch, screenshots and logs |
| Maestro | Black-box mobile UI flows |
| Patrol | Flutter-aware end-to-end and native interactions |
| Flutter Test | Widget and integration tests |
| Dart Test | Isolated Dart logic |
| Flutter Analyze | Static analysis |
| Python | Orchestration, evidence processing and reporting |
| Pillow / image diff | Screenshot comparison |
| Jinja2 | HTML report generation |

Only use tools that are actually installed and available. Do not claim a tool or check ran when it did not.

## Repository structure

```text
.
├── SKILL.md
├── AGENTS.md
├── README.md
├── README-UPGRADE-NOTES.md
├── references/
│   ├── DEEP-CODEBASE-AUDIT.md
│   ├── FEATURE-TO-TEST-MATRIX.md
│   ├── AMBIGUITY-AND-USER-CLARIFICATION.md
│   ├── ANTI-SLOP-FLUTTER-UI-AUDIT.md
│   ├── UPSTREAM-TOOLS-AND-LICENSES.md
│   ├── advanced-test-case-library.md
│   ├── test-case-library.md
│   ├── ui-ux-standards.md
│   └── bug-severity-guide.md
├── scripts/
│   ├── device_check.py
│   ├── capture_screenshot.py
│   └── generate_report.py
└── examples/
    └── results.example.json
```

## Install the skill

Clone the repository:

```powershell
git clone https://github.com/CodeByAliReza/Flutter-QA-Agent-skill.git
cd Flutter-QA-Agent-skill
```

Copy the entire folder into your agent's skills directory, preserving `SKILL.md` and `references/`. Register/enable it according to your agent framework.

For agents that read project-level instructions, keep `AGENTS.md` in the Flutter application repository root (or merge its instructions into your existing agent entry-point file). It routes the agent through the mandatory audit and clarification gates.

## Windows prerequisites

- Python 3.10+
- Android Studio and Android SDK Platform-Tools
- Android emulator or USB-debugging-enabled Android device
- Flutter and Dart SDK for white-box tests
- Optional Maestro and Patrol

Check device connectivity:

```powershell
adb version
adb devices -l
python scripts\device_check.py
```

Capture a screenshot:

```powershell
python scripts\capture_screenshot.py --name home-screen
```

For multiple devices:

```powershell
python scripts\capture_screenshot.py --serial emulator-5554 --name home-screen
```

Generate a sample HTML report:

```powershell
Copy-Item examples\results.example.json results.json
python scripts\generate_report.py --input results.json --output report.html
```

## Report outputs

The intended complete campaign produces:
- `audit/`: project profile, file inventory, architecture, features, routes, APIs, permissions and open questions.
- `test-plan/`: feature-to-test traceability matrix and generated cases.
- `report.html`: human-readable findings and evidence.
- `results.json`: machine-readable test outcomes.
- `screenshots/` and `logs/`: evidence.
- Visual diffs and execution trace where supported.

Statuses include PASS, FAIL, BLOCKED, SKIPPED, NOT_EXECUTED, INCONCLUSIVE and NEEDS_REQUIREMENT. Generated tests and executed tests are counted separately.

## Bundled upstream UI-quality references

The repository includes selected upstream Anti-Slop files under `vendor/anti-slop/`:

- `antislop.md` — core purpose filter and delivery gate.
- `skills/antislop-ui/SKILL.md` — visual composition and component review.
- `skills/antislop-human/SKILL.md` — accessibility, contrast, focus and human factors.
- `skills/antislop-layoutmobile/SKILL.md` — responsive/mobile layout guidance.
- Related MIT license notices are included alongside the bundled material.

It also includes `vendor/ui-review-agent/REFERENCE.md`, which adapts its deterministic layout, accessibility, screenshot-diff, evidence and safe-exploration ideas to Flutter. The upstream UI Review Agent itself is Playwright/browser-oriented; its runtime is **not** a drop-in Flutter native tester. Its MIT license notice is included.

See `references/UPSTREAM-TOOLS-AND-LICENSES.md` for source links and integration boundaries.

## Safety and trust

- Test only apps and environments you are authorized to test.
- Prefer test accounts, staging builds and synthetic data.
- Do not submit real payments, delete production data or send external messages during autonomous exploration.
- Stop before irreversible actions unless explicitly authorized.
- Redact credentials and personal data from screenshots and logs.
- Mark incomplete audits as PARTIAL.
- Keep confirmed defects separate from suspected defects and subjective UX recommendations.

## Current implementation status

This repository is a **skill specification and starter toolkit**, not yet a fully autonomous runtime. The reference files enforce the audit, feature-mapping, clarification and reporting process; the helper scripts perform basic ADB preflight, screenshot capture and sample HTML report generation. Full autonomous discovery/execution requires an AI agent runtime and configured device automation tools.

## Contributing

Issues and pull requests are welcome—especially for:
- Better Flutter source-code inventory and feature extraction.
- Improved route/API/state dependency mapping.
- More test patterns for Flutter packages and platform plugins.
- Deterministic layout/accessibility/visual checks.
- Better device matrix and report evidence.
- Demonstrations using safe sample Flutter applications.

## Credits

Inspired by the QA and UI-quality ideas in:
- [Anti-Slop](https://github.com/miqdadbadjuber/anti-slop)
- [UI Review Agent](https://github.com/MartinCastroAlvarez/ui-review-agent)

Please consult the upstream repositories and preserve their licensing and attribution when reusing their code or substantial text.

---

**Do not test a few screens and call it done. Audit the code. Map the features. Ask what is unclear. Then test every reachable, relevant path you can safely verify.**
