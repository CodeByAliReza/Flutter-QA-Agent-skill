# QA skill upgrade

This update adds a source-first, feature-complete testing gate.

## Mandatory workflow
1. Deep codebase audit and file inventory.
2. Architecture and dependency tracing.
3. Complete feature and workflow catalogue.
4. Feature-to-test traceability matrix.
5. Ambiguity review and user clarification checkpoint.
6. Safe runtime execution.
7. Evidence-based reporting.

## New references
- references/DEEP-CODEBASE-AUDIT.md
- references/FEATURE-TO-TEST-MATRIX.md
- references/AMBIGUITY-AND-USER-CLARIFICATION.md
- references/ANTI-SLOP-FLUTTER-UI-AUDIT.md
- references/UPSTREAM-TOOLS-AND-LICENSES.md

## Upstream inspirations
- Anti-Slop: https://github.com/miqdadbadjuber/anti-slop
- UI Review Agent: https://github.com/MartinCastroAlvarez/ui-review-agent

UI Review Agent is a browser-based web UI reviewer. Its deterministic-first layout, accessibility, visual regression, sandbox and reporting ideas are adapted conceptually for Flutter; it is not a native Flutter device runner.
