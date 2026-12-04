# Ambiguity Review and User Clarification Gate

Do not invent product requirements. Surface ambiguities before requirement-dependent tests or any destructive/irreversible test.

## Find ambiguity in
- Missing/conflicting validation limits.
- Required vs optional fields.
- File type, size, dimensions and upload-count policy.
- Role/permission expectations.
- Conflicting behaviors across screens.
- API contract vs UI mismatch.
- TODO/FIXME and unfinished work.
- Feature flags, subscriptions and environment settings.
- Data deletion/retention, retry and duplicate policies.
- Calculations, rounding, date/time rules and state transitions.
- Undefined design/accessibility standards.

## Create audit/clarification-questions.md
For each issue record ID, feature ID, exact question, evidence/source path and line, why the answer changes testing, safe default for non-destructive exploration, and whether execution is blocked.

## Ask focused questions
Present the feature catalogue and proposed test plan, then ask consolidated, prioritized questions. Do not ask about facts established by code, docs, tests or safe observation.

Examples:
- “The image picker accepts JPEG and PNG, but no maximum size is defined. What is the limit, and should oversized images be rejected or compressed?”
- “This profile field has no visible maximum. What is the intended character limit?”
- “Guest and authenticated routes both exist. Which roles should be covered, and what approved test accounts are available?”
- “Delete appears permanent. Should this run against disposable test data, or remain blocked?”

Be thorough about material ambiguity, but do not overwhelm the user with trivial style questions. Offer “use code-observed behavior provisionally” for safe exploration, and label it as provisional.

For payments, external messages, deletion, account changes or production mutations, require explicit authorization and safe test data. If the user is unavailable, execute only safe tests whose expectations are grounded; mark others NEEDS_REQUIREMENT or BLOCKED.

## Checkpoint outcomes
Record one: APPROVED, PROVISIONAL, BLOCKED or NOT_REQUIRED. Do not begin the full execution campaign until the checkpoint is recorded.
