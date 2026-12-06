# Claude Sonnet 5.5 — Task prompt library

> **Version:** 2.2.0
> **Target:** Claude Sonnet 5.5  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Implement a scoped product improvement

Inspect the relevant UI or service, its callers, shared components, styles, data contracts, and tests. Implement the requested improvement using existing patterns and design tokens. Include loading, empty, error, and responsive states where relevant. Avoid disconnected demo code. Add focused tests, run the available checks, and report the exact implementation and any environment limitation.

## 2. Fix a regression without collateral changes

Trace the regression from the observed failure to the first incorrect state or contract. Compare the current code with the expected behavior and nearby working paths. Make a focused correction, add a test that would have caught the regression, and run targeted checks. Review the diff for unrelated edits and compatibility impact.

## 3. Refactor a repetitive implementation safely

Identify genuinely duplicated behavior and its invariants before extracting shared logic. Check all call sites and differences in lifecycle, error handling, and configuration. Refactor in a narrow slice, preserve observable behavior, and add or update tests to cover every affected variant. Avoid a new abstraction when the duplication is not stable.


## 4. Polished user-facing feature delivery

Implement the requested user-facing feature within the existing design system. Inspect current screens/components, routing, state, API/data contracts, localization and tests. Match the project's visual and interaction patterns rather than introducing a parallel component system. Cover loading, empty, success, validation, error, disabled, responsive and keyboard states as applicable. Implement all required backend and persistence wiring, not a clickable mock. Add behavior-focused tests, run build/type/lint checks available, and inspect the final diff for accessibility and regression gaps. Report what is complete and what remains unverified.

