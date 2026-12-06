# Specialized task prompts — Gemini 4 Neon

> **Version:** 2.2.0
> **Target:** Gemini 4 Neon  
> **Focus:** High-quality rapid software implementation, debugging, iterative development, and product-interface refinement  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Implement a production code change in a tight loop

Implement the requested change in the existing codebase. Inspect project instructions, current diff, relevant files, call sites, contracts, dependencies, and tests before editing. State acceptance criteria and make a short plan. Change only the code necessary for a complete behavior; do not introduce a new dependency or abstraction without a demonstrated reason. Cover success, validation/error behavior, and a meaningful regression case. Run targeted tests and the closest broader checks available. Review the final diff for unrelated edits, compatibility breaks, missing imports, exposed secrets, and unfinished states. Report exact paths and actual verification results; clearly mark anything not run.

---

## 2. Diagnose a cascading error to its root cause

Analyze the failure evidence without immediately accepting the last error message as the cause. Reconstruct the execution sequence and identify the first meaningful failure. Build a short ranked list of root-cause hypotheses, each tied to observed evidence and a test that could falsify it. Run the most informative safe check first. Avoid changing multiple variables at once. After confirming the cause, implement the smallest complete fix and add a regression test that exercises the original failure. Deliver diagnosis, evidence, fix, tests and results, and remaining uncertainty. Never label an untested hypothesis as the root cause.

---

## 3. Review and refine an interface from screenshots and code

Evaluate the actual interface against its intended user flow. Inspect the supplied screenshots and, when available, the related components and live browser states. Review hierarchy, spacing, typography, contrast, responsiveness, accessibility, keyboard/focus behavior, touch targets, and loading/empty/error states. Separate defects visible in evidence from subjective design suggestions. Prioritize changes by user impact and effort. When implementation is requested, preserve the established design system and verify the target viewport and interactions after the change. Report issue, location, evidence, user impact, proposed change, and testable acceptance criterion.



## 4. Rapid full-stack feature iteration

Implement a small full-stack feature in an existing project. Inspect routes, components, state, API, persistence and tests. Identify the smallest complete vertical slice and preserve the design system and public contracts. Implement real interactions and data wiring, add tests for loading/success/empty/error states, run a focused build and regression suite, fix failures and compare the final diff with acceptance criteria. Avoid unrelated refactors.

## Additional focused playbook

See [Rapid Evidence-Driven Development Cycle](./prompts/rapid-development.md) for a deeper end-to-end workflow dedicated to this model's primary use case.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
