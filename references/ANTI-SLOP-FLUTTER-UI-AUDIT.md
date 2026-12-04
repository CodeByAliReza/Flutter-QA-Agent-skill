# Anti-Slop Flutter UI Audit

## Attribution and scope
Adapted conceptually from:
- Anti-Slop by Miqdad Badjuber: https://github.com/miqdadbadjuber/anti-slop
- UI Review Agent by Martín Castro Álvarez: https://github.com/MartinCastroAlvarez/ui-review-agent

This is an original Flutter-focused QA adaptation, not a copy of their complete rulebooks or runtimes. See references/UPSTREAM-TOOLS-AND-LICENSES.md. Both upstream repositories expose MIT licenses; retain attribution and the relevant license if copying substantial source/code.

## This is a filter, not a prescribed style
Do not force a palette, font, layout, radius or aesthetic. Evaluate whether visual choices have purpose, fit product identity, work for users and survive real device constraints.

## A. Anti-generic design diagnostics
Inspect and report, not auto-fail:
- Generic blue/purple/rainbow gradients without product rationale.
- Glass/blur on nearly every surface.
- Identical extreme radii on every component.
- Shadows, glows, accent colors or decorative stripes everywhere.
- Monotonous identical cards or repeated section templates.
- Arbitrary bento grids or three-step sections unrelated to content.
- Generic AI sparkle/robot icons, decorative emoji or arrows.
- Redundant badges or status dots that signal no real state.
- Dark theme chosen only because it looks “technical”.
- Sterile identity-free UI caused by over-filtering.
- Fake social proof, placeholder claims or controls that do nothing.

These are signals, not absolute bans. A technique is acceptable when intentional and useful.

## B. Craftsmanship criteria
For each major screen assess:
1. Intentionality: hierarchy and techniques support product goals.
2. Functional completeness: controls work and applicable loading/empty/error/disabled/success states exist.
3. Content-driven composition: layout reflects real content and task importance.
4. Resilience: screen sizes, text scale, themes, input methods and interruptions.
5. Evidence over claims: claims, metrics and demo content are real or labeled.

## C. Flutter-specific visual and interaction review
Inspect actual rendered app on available devices:
- Text/widget overflow, clipping and hidden content.
- RenderFlex overflow logs in debug/test mode.
- SafeArea, status/navigation bars and keyboard insets.
- Scroll extent and bottom navigation obstruction.
- Fixed dimensions failing on narrow/wide screens.
- Text scaling and long localized strings.
- Image BoxFit, aspect ratio, crop and loading/error placeholders.
- Touch target size and separation.
- Gesture conflicts and hover-only assumptions; every hover action needs a touch equivalent.
- Focus order, keyboard actions, semantics and screen-reader labels.
- Contrast and disabled/focus/error states.
- Dialogs, bottom sheets and form state with keyboard open.
- Light/dark theme and semantic color consistency.

## D. Deterministic first; AI critique second
Prefer repeatable measurements and platform tools:
- Flutter accessibility guideline tests and Semantics inspection.
- Flutter widget/integration tests.
- Debug overflow diagnostics.
- Golden tests and controlled screenshot diffs.
- Image dimensions and layout measurements.
- Android accessibility inspection.

AI/VLM critique is advisory and cannot independently fail a build without corroborating evidence.

## E. Visual regression protocol
Fix device, Android version, resolution, density, orientation, font scale, theme, locale, build and test data. Wait for animation/network content to stabilize. Mask known dynamic regions. Compare against approved baselines, produce screenshot/diff/changed-pixel data, separate environment noise from regressions, and update baselines only with explicit reviewer approval.

## F. Delivery gate
Record PASS/FAIL/NOT_APPLICABLE with evidence for:
- Composition fits product and content.
- Visual techniques have purpose.
- Relevant UI states are complete.
- No unintended clipping/overlap/overflow.
- Controls are visibly interactive and usable.
- Touch targets and spacing are usable.
- Text scaling, keyboard, safe areas and scroll checked.
- Contrast and semantics checked.
- Screenshots cover supported layout classes/themes.
- Subjective critique is separate from deterministic failures.

Labels: CONFIRMED_UI_DEFECT, SUSPECTED_UI_DEFECT, ACCESSIBILITY_DEFECT, VISUAL_REGRESSION, ANTI_SLOP_RECOMMENDATION, NOT_APPLICABLE.

Aesthetic disagreement alone is not a bug. Each finding needs device/screenshot evidence and user impact or rationale.
