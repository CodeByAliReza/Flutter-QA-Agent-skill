# Bug Severity and Priority Guide

Severity describes user/business impact. Priority describes how urgently the team should fix it. Do not confuse them.

## Severity

### Critical
A core app function is unusable for most users, data is irrecoverably lost/corrupted, or there is a serious security/privacy exposure. Confirmed and reproducible evidence is required.

### High
A major workflow is broken, important data is incorrect, users are blocked from a significant feature, or a serious accessibility barrier affects a key task. No reasonable workaround exists.

### Medium
A feature is impaired but a workaround exists, validation is inconsistent, or a meaningful UI/UX problem affects task completion.

### Low
Minor visual inconsistency, cosmetic issue, wording improvement or low-impact edge case.

## Priority

- P0: Immediate response; severe active impact.
- P1: Fix in the next urgent release.
- P2: Schedule in normal development.
- P3: Backlog or polish.

## Finding template

```json
{
  "id": "BUG-001",
  "title": "Registration form submits without required email",
  "severity": "High",
  "priority": "P1",
  "type": "Functional",
  "status": "Confirmed",
  "environment": "Android version/device/build",
  "preconditions": ["Registration screen is open"],
  "steps_to_reproduce": ["Leave email empty", "Complete other required fields", "Tap Submit"],
  "expected": "Submission is blocked with a clear validation message",
  "actual": "Registration request is submitted",
  "impact": "Invalid account data may be created",
  "evidence": ["screenshots/BUG-001.png"],
  "reproducibility": "2/2 attempts",
  "recommendation": "Enforce required-field validation before submission"
}
```

## Classification rules

- Do not assign Critical based on speculation.
- A visual preference is not automatically a bug.
- Separate confirmed defects from suspected defects.
- State when a test was blocked by network, permissions or unavailable test data.
- Include a workaround when one exists.
- Do not infer security impact without evidence.