# Flutter UI, UX and Accessibility Review Standards

## Evidence hierarchy
1. Product design specifications and approved designs.
2. Application design tokens and shared components.
3. Platform accessibility guidance.
4. Consistency across the application.
5. General usability heuristics.

Do not treat personal aesthetic preference as a confirmed defect.

## Layout review
Inspect:
- Overflow and clipping.
- Alignment and spacing consistency.
- Responsive behavior across supported dimensions.
- Scroll reachability.
- Keyboard and safe-area interactions.
- Dialog and bottom-sheet sizing.
- Text wrapping and scaling.
- Image aspect ratio and crop.
- Loading, empty, success and error states.
- System bars and navigation insets.

## Typography
Check hierarchy, readability, line height, truncation, scaling and consistency. Compare against design tokens if present. Do not impose arbitrary font sizes.

## Color and contrast
Check text/background contrast, disabled states, focus states and status colors. Ensure information is not communicated by color alone. Use approved design tokens when available.

## Touch and interaction
Check target size, spacing between adjacent actions, focus order, feedback after activation, disabled state clarity and prevention of accidental duplicate actions.

## Accessibility
Inspect semantic labels, screen-reader announcements, traversal order, text scaling, contrast, focus, icon-only controls and error association. Use platform accessibility inspection tools when available.

## UX heuristics
Evaluate:
- Visibility of system status.
- Match between language and user expectations.
- User control and recovery.
- Consistency.
- Error prevention.
- Recognition rather than recall.
- Efficient common workflows.
- Clear error diagnosis and recovery.
- Helpful empty states.

## Reporting
For every finding include:
- Screen and component.
- Device dimensions and font scale.
- Steps to reproduce.
- Screenshot evidence.
- User impact.
- Whether it is a confirmed defect or recommendation.
- Suggested improvement.