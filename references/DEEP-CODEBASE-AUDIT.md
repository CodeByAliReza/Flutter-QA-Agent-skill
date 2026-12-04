# Mandatory Deep Codebase Audit Protocol

This is a hard gate. Do not start test execution until the audit, feature map, coverage plan and ambiguity review are complete.

## 1. Establish project identity
Record repository root, project type, Flutter/Dart versions, SDK constraints, app IDs, flavors, entry points, supported platforms, dependencies, navigation/state-management solutions, APIs, persistence, authentication, external services, build variants and CI.

## 2. Inventory relevant files
Recursively list files. Exclude only known generated/build/cache/binary folders such as .git, .dart_tool, build, Pods and Gradle caches; record exclusions.

Inspect all relevant files, not only names. At minimum inspect when present:
- pubspec.yaml, pubspec.lock, analysis_options.yaml
- lib/**, test/**, integration_test/**
- android/** and relevant ios/**
- assets, fonts, localization, themes
- README/docs/API/design/architecture files
- CI workflows, scripts, environment templates
- code-generation configuration and generated-code references

For each relevant file record path, layer/type, inspected status, responsibilities, features/symbols, dependencies/callers and follow-up.

## 3. Trace architecture
Map app startup, dependency injection, routes/guards/deep links, state management, repositories, services, data sources, models/serialization, API endpoints, local DB/cache/preferences, auth/roles, background tasks, notifications, camera/media/location, platform channels, feature flags and shared design components.

For each user-facing feature trace UI → state/controller → domain/service → API/database/platform dependency → resulting UI state. Record source path and class/function evidence.

## 4. Enumerate features from multiple signals
Cross-check routes, screens/widgets, controls/actions/forms, API clients/endpoints, repository methods, models/entities, background/platform capabilities, tests and documentation.

Flag reachable UI without backend wiring, API operations without UI, orphaned services/models, hidden feature flags/role gates, TODO/FIXME, not-implemented paths and partially implemented features.

A feature is catalogued only when its entry point, behavior, dependencies, states, permissions, data effects and evidence are described or explicitly unknown.

## 5. Model states and workflows
For every feature consider initial, loading, success, empty, validation/error, offline/timeout, permission-denied, retry, cancellation/back-navigation, persistence/restart and role/auth variants.

## 6. Required audit artifacts
Create:
- audit/project-profile.md
- audit/file-inventory.csv
- audit/architecture-map.md
- audit/feature-catalogue.md
- audit/screen-route-map.md
- audit/api-data-map.md
- audit/permissions-and-integrations.md
- audit/unknowns-and-ambiguities.md
- audit/audit-progress.json

Feature catalogue fields: stable feature_id, name, user value, screen/route, components, entry points, source files, backend/data dependencies, states, roles/permissions, risk, testability, unknowns and confidence.

## 7. Completeness gate
Verify every route, primary screen, public action/button/form, repository/service/API operation, model/entity, feature flag and role gate is accounted for. Map existing tests to features. Include error, empty, loading, offline and permission states. Mark audit PARTIAL if any relevant source was not inspected.

## 8. Do not test yet
Runtime exploration is a separate corroboration pass. It cannot substitute for source audit. Move to test design only after artifacts exist. Persist progress instead of claiming completion when context/time limits interrupt the audit.
