# Feature-to-Test Traceability and Test Plan

Every discovered feature must map to tests or an explicit reason it cannot be tested. No feature may disappear from the plan.

## Required matrix
Create test-plan/feature-test-matrix.csv with columns:
feature_id,feature_name,source_evidence,entry_route,role,workflow,scenario_type,test_id,expected_source,priority,execution_method,status,reason_if_not_tested.

## Generate applicable test dimensions for EACH feature
1. Happy path.
2. Negative/invalid inputs.
3. Boundary-value tests based on actual requirements/code limits.
4. State transitions.
5. Loading, empty, success and error states.
6. Network timeout/offline/server errors.
7. Permission granted/denied/revoked.
8. Authentication and role/authorization variants.
9. Duplicate/repeated/concurrent interactions.
10. Back navigation, cancel and interruption.
11. Persistence and restoration.
12. UI layout, semantics and accessibility.
13. Device/OS/screen-size/orientation variations.
14. Visual regression where stable baselines exist.
15. Safe security/privacy checks.
16. Regression of known issues.

Mark a dimension N/A with a reason only if it genuinely does not apply.

## For every test case record
Stable ID, feature ID, screen, component, workflow, category, priority, preconditions, approved account/role, data, setup/cleanup, reproducible steps, expected result and its evidence source, actual result, execution status, evidence paths, severity and reproducibility if failed.

## Completeness criteria
For every feature cover each interactive control, each distinct business rule, every validator and documented boundary, every API/data mutation with success and safe error cases, key state transitions, permission/role conditions and visible error/recovery states.

Create cross-feature groups for auth, navigation, networking, theme, localization, file upload and persistence.

## Review before execution
Count discovered features, features with test cases, features with no tests (and reason), test cases by feature/category, requirements with no tests, tests with unclear expectations, and high-risk features/coverage.

Never omit an untestable feature: keep it in the matrix as BLOCKED, N/A or NEEDS_REQUIREMENT with explanation.
