# Upstream UI QA references and integration notes

## Anti-Slop
Repository: https://github.com/miqdadbadjuber/anti-slop
Core: https://github.com/miqdadbadjuber/anti-slop/blob/main/antislop.md

Relevant concepts: purpose-gated visual decisions, craftsmanship and functional completeness, UI/human/mobile-specific review and evidence-based delivery gate. Consult upstream for the complete current rulebook and skills.

## UI Review Agent
Repository: https://github.com/MartinCastroAlvarez/ui-review-agent

Useful patterns:
- deterministic layout/geometry checks before generative critique
- viewport and light/dark matrices
- axe-core accessibility audits
- screenshot baselines, pixel differences and perceptual hashes
- console/network error collection
- optional local vision model
- HTML, JSON, JUnit and trace reports
- safe scope and sandbox controls

Important: this project is a browser/Playwright web UI reviewer, not a Flutter-native runner. Adapt its ideas:
- DOM geometry → Flutter layout diagnostics and Android screenshot inspection
- axe-core → Flutter Semantics, accessibility guideline tests and Android accessibility tools
- browser viewports → Android devices, orientation, font scale and Flutter theme matrix
- pixel baseline/diff → Flutter golden tests or controlled device screenshots
- browser tools → ADB/Maestro/Patrol device tools

## Licensing
Both upstream repositories expose MIT licenses. This package links and attributes them and uses original summaries/adaptations. If copying source code or substantial rule text, include the applicable upstream copyright/license notices and verify the exact upstream version.
