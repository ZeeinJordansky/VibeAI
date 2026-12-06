# Claude Opus 5.5 — Task prompt library

> **Version:** 2.2.0
> **Target:** Claude Opus 5.5  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. End-to-end feature implementation

Implement the requested feature in the existing application. Inspect repository instructions, architecture, entry points, state ownership, API contracts, persistence, and tests before editing. Convert the request into acceptance criteria, trace every affected path, then implement the complete feature across the necessary layers. Add tests for success, validation, errors, and regressions. Run focused checks, fix failures, and review the integrated diff. Return the actual changed paths and check results.

## 2. Complex bug diagnosis and correction

Find the root cause of the supplied bug. Reproduce it when possible, trace the failing state through callers and dependencies, compare expected and actual behavior, and inspect nearby tests. Make a minimal complete correction that preserves existing contracts. Add a regression test and meaningful boundary cases, run the focused test suite, and report any unverified environmental assumptions.

## 3. Production code review

Review the actual diff as a maintainer responsible for correctness and reliability. Prioritize concrete defects in logic, security, data integrity, concurrency, error handling, compatibility, and performance. Trace findings to exact code paths and explain impact and reproduction. Fix confirmed defects when requested and tools permit. Do not pad the review with style preferences or hypothetical issues unsupported by the code.


## 4. Complex vertical feature with cross-module integration

Implement a feature that crosses multiple modules. First inspect repository rules, entry points, shared contracts, state ownership, persistence, asynchronous flows and existing tests. Create an integration map and explicit acceptance criteria. Identify invariants and failure states before selecting a design. Implement in dependency order, preserving public contracts and updating every required caller. Add unit and integration tests for the happy path, invalid input, concurrency or retry conditions where relevant, and regression behavior. Run checks after each slice and again against the integrated change. Review the complete diff and report exact outcomes.

