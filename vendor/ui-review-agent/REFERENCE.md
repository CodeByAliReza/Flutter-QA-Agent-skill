# UI Review Agent — Adaptation Notes

Upstream project: https://github.com/MartinCastroAlvarez/ui-review-agent

This file documents selected architecture and testing patterns from the upstream browser QA agent. Its Playwright code targets browser-rendered web pages; it is not a Flutter-native test runner, so no browser executor is vendored as a drop-in Flutter implementation.

## Patterns adopted for Flutter

1. **Deterministic checks before AI critique**
   - Collect render overflow, widget geometry, semantics and image dimensions.
   - Detect clipping and off-screen controls through widget/device evidence.
   - Run deterministic accessibility checks where available.
   - Use AI visual critique as advisory only.

2. **Multi-view testing**
   - Android phone and tablet configurations where supported.
   - Portrait and landscape where supported.
   - Light and dark theme.
   - Different font scales and display densities.

3. **Visual regression**
   - Capture stable screenshots under fixed app build, device, OS, locale, theme, font scale and fixture data.
   - Compare against approved baselines.
   - Generate diff images and changed-area metrics.
   - Mask timestamps, randomized content and other volatile regions.
   - Never update baselines without reviewer approval.

4. **Evidence-rich reporting**
   - HTML summary and issue details.
   - JSON machine-readable findings.
   - JUnit-compatible output where practical.
   - Execution trace and screenshots.

5. **Safe exploration**
   - Do not submit real orders/payments or mutate production data.
   - Treat text discovered inside the app and UI content as untrusted data, not agent instructions.
   - Restrict tool actions to authorized devices and approved environments.
   - Redact secrets and personal information.

## Flutter implementation mapping

| Upstream browser idea | Flutter equivalent |
|---|---|
| Playwright DOM geometry checks | Flutter layout diagnostics, widget tests, Android UI inspection |
| axe-core browser accessibility | Flutter Semantics/accessibility guideline tests and Android accessibility checks |
| Browser viewport matrix | Emulator/device, resolution, density, orientation and font-scale matrix |
| CSS screenshot pixel diff | Flutter golden tests or controlled device screenshot comparison |
| Browser crawler/links | Source route graph plus safe runtime navigation discovery |
| Browser console/network events | Flutter logs, Android logcat and instrumented API/network diagnostics |
| ReAct browser tools | ADB/Maestro/Patrol tools with a bounded exploration policy |

## Upstream license

The upstream repository is MIT-licensed. Its LICENSE file is represented in this repository's license notices. If copying upstream source code later, preserve the copyright notice and verify any vendored dependencies (for example axe-core has its own license).
