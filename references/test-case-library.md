# Test Case Design Guide

## Test design techniques

Use the following techniques for each discovered feature:

1. Positive testing: valid inputs and intended workflow.
2. Negative testing: invalid, missing or unsupported inputs.
3. Boundary-value analysis: values at, below and above documented limits.
4. Equivalence partitioning: representative values from valid and invalid classes.
5. State-transition testing: verify allowed and disallowed state changes.
6. Exploratory testing: investigate behavior not covered by explicit cases.
7. Regression testing: rerun previously failing or high-risk tests.
8. Interruption testing: background, network loss, permission denial and app restart.
9. Compatibility testing: supported devices, OS versions, screen sizes and orientations.

## Test case template

```json
{
  "id": "FORM-001",
  "category": "form_validation",
  "title": "Reject an empty required email",
  "screen": "Registration",
  "component": "Email field",
  "preconditions": ["Registration screen is open"],
  "test_data": [""],
  "steps": ["Leave email empty", "Complete other required fields", "Tap Submit"],
  "expected": "Submission is blocked and an email validation message is shown",
  "expected_source": "Registration acceptance criteria",
  "status": "NOT_EXECUTED",
  "actual": null,
  "severity": null,
  "evidence": [],
  "notes": []
}
```

## Test quality rules

- One test should verify one principal behavior.
- Steps must be reproducible.
- Expected outcomes must be observable.
- Include preconditions and test data.
- Keep credentials and secrets out of test data and evidence.
- Avoid hard-coded assumptions about limits.
- Record requirement source.
- Keep test IDs stable across runs.
- Separate automated execution from manual review.
- Mark tests as blocked or inconclusive when evidence is insufficient.