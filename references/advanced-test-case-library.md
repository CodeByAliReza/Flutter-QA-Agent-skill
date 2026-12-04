# Advanced Flutter QA Test Case Library

Use this library to generate tests relevant to the discovered application. Do not run every test blindly. Determine supported file types, limits, workflows and requirements first.

## 1. Image and file upload

| ID | Scenario | Expected result |
|---|---|---|
| IMG-001 | Upload valid JPG | Accepted if JPG is supported |
| IMG-002 | Upload valid JPEG | Accepted if JPEG is supported |
| IMG-003 | Upload valid PNG | Accepted if PNG is supported |
| IMG-004 | Upload unsupported PDF | Rejected with useful feedback |
| IMG-005 | Upload unsupported format | Rejected according to policy |
| IMG-006 | Upload file at configured size limit | Accepted if inclusive limit |
| IMG-007 | Upload file just above configured limit | Rejected or handled per requirement |
| IMG-008 | Upload corrupted image | Graceful error; no crash |
| IMG-009 | Upload zero-byte file | Rejected |
| IMG-010 | Upload high-resolution image | No crash; processing follows requirements |
| IMG-011 | Upload very wide/tall image | Correct orientation and display |
| IMG-012 | Upload maximum permitted count | Accepted |
| IMG-013 | Exceed permitted count | Extra files prevented or rejected |
| IMG-014 | Upload same image twice | Duplicate policy followed |
| IMG-015 | Remove selected image | Removed from preview and pending upload |
| IMG-016 | Replace selected image | New image replaces old one |
| IMG-017 | Cancel picker | Return safely; no unintended state change |
| IMG-018 | Deny media permission | Explain and recover gracefully |
| IMG-019 | Revoke permission in settings | App handles unavailable permission |
| IMG-020 | Interrupt upload/network | Error and retry behavior correct |
| IMG-021 | Retry failed upload | No unintended duplicate |
| IMG-022 | Misleading file extension | Validate actual content where supported |
| IMG-023 | Unicode filename | Handled safely |
| IMG-024 | Large batch upload | No crash or uncontrolled resource use |

Inspect configured file size, dimensions, count, compression and MIME rules before boundary tests. Use synthetic test fixtures, not private user files.

## 2. Text fields and forms

| ID | Scenario | Expected result |
|---|---|---|
| TXT-001 | Empty required field | Validation shown |
| TXT-002 | Empty optional field | Allowed if specified |
| TXT-003 | Spaces-only value | Rejected where meaningful text required |
| TXT-004 | Minimum valid length | Accepted |
| TXT-005 | Below minimum length | Rejected |
| TXT-006 | Maximum valid length | Accepted |
| TXT-007 | Above maximum length | Rejected or constrained |
| TXT-008 | Extremely long input | No crash or layout corruption |
| TXT-009 | Paste oversized text | Constraints enforced |
| TXT-010 | Leading/trailing spaces | Trim/retain according to requirements |
| TXT-011 | Multiple spaces | Handled consistently |
| TXT-012 | Emoji and Unicode | Supported or rejected intentionally |
| TXT-013 | Special characters | Validated appropriately |
| TXT-014 | Newline in single-line field | Prevented or handled appropriately |
| TXT-015 | Rapid typing | No unexpected data loss |
| TXT-016 | Clear field after error | Validation state updates |
| TXT-017 | Submit multiple invalid fields | Errors are clear and associated |
| TXT-018 | Submit during loading | Duplicate request prevented |
| TXT-019 | Keyboard covers submit button | User can reach the action |
| TXT-020 | Navigate away with unsaved data | Confirmation/preservation per design |

### Email
Test valid address, missing `@`, missing domain, multiple `@`, whitespace, long values, uppercase and internationalized addresses if supported.

### Phone
Test valid local/international number, country code, too few/many digits, leading zero, alphabetic characters and formatted paste.

### Password
Test minimum/maximum length, configured complexity, mismatch, empty value, visibility toggle and long input. Do not log passwords or include them in screenshots.

### Numeric
Test zero, negative, positive, decimal, precision, very large values, alphabetic input, leading zeros and source-defined boundaries.

## 3. UI layout and responsiveness

| ID | Scenario | Expected result |
|---|---|---|
| UI-001 | Text overlaps button | No unintended overlap |
| UI-002 | Render overflow | No unintended overflow |
| UI-003 | Inconsistent margins/padding | Compare with app design system |
| UI-004 | Image distortion | Aspect ratio and crop match intent |
| UI-005 | Button outside viewport | Action remains reachable |
| UI-006 | Small supported screen | Layout remains usable |
| UI-007 | Large screen/tablet | Layout adapts appropriately |
| UI-008 | Landscape orientation | Supported layout remains usable |
| UI-009 | Large system font | Text remains readable |
| UI-010 | Keyboard open | Important controls remain reachable |
| UI-011 | Safe area/system bars | Content is not obscured |
| UI-012 | Long scroll content | All intended content reachable |
| UI-013 | Dialog on small screen | Dialog fits or scrolls |
| UI-014 | Light theme | Colors and contrast are appropriate |
| UI-015 | Dark theme | Colors and contrast are appropriate |
| UI-016 | Bottom navigation | Does not obscure content |
| UI-017 | Long localized text | No clipping or overflow |
| UI-018 | Loading/empty/error states | Layout remains stable |

Use actual design tokens where available. If there is no design system, report inconsistencies as observations rather than inventing mandatory pixel values.

## 4. UX and functional behavior

- Loading indicator appears for operations that take time.
- Success feedback is understandable.
- Error feedback explains the problem and next step.
- Empty states guide the user.
- Search with no results is handled.
- Rapid repeated taps do not trigger duplicate actions.
- Back navigation behaves consistently.
- Unsaved form data is handled predictably.
- Permission denial provides a recovery path.
- Network failure provides retry/recovery where appropriate.
- Destructive actions have appropriate confirmation.
- Session expiration is understandable.
- Offline state is handled according to requirements.

## 5. Business logic

Generate tests from discovered business rules:
- Calculation correctness and rounding.
- Zero, negative and maximum values.
- Discount/tax/fee calculations.
- Quantity and inventory boundaries.
- Duplicate record prevention.
- Authorization and role restrictions.
- Valid and invalid status transitions.
- Date/time boundaries and invalid combinations.
- State persistence after navigation/restart.
- Concurrent or repeated actions.
- API error and partial-response handling.

For each calculation, independently calculate expected values from documented rules. Never invent a business rule.

## 6. Accessibility

- Meaningful controls have accessible labels.
- Screen-reader order is logical.
- Touch targets are usable.
- Text can scale.
- Contrast is adequate.
- Focus is visible and predictable.
- Errors are announced or associated with fields.
- Images have semantics where meaningful.
- Icon-only controls have labels.
- Color is not the sole indicator of state.

## 7. Security and privacy checks (safe scope)

- Sensitive values are not exposed in UI/logs/screenshots.
- Authentication and authorization are enforced in ordinary workflows.
- Session expiry is handled.
- Permission denial is handled.
- Upload validation is consistent with requirements.
- Unexpected API responses do not crash the app.
- User input is safely handled and displayed.

Do not perform exploitation, brute force, denial-of-service, access-control bypass or production data mutation. Security testing must remain within explicit authorization and safe test scope.