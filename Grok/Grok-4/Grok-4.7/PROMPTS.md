# Grok 4.7 — Task prompt library

> **Version:** 2.2.0
> **Target:** Grok 4.7  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Agentic feature delivery in an existing repository

Take ownership of the requested feature. Inspect repository guidance, current branch and diff, architecture, API contracts, dependencies, tests, and deployment assumptions. Trace every affected execution path, define acceptance criteria, implement the complete feature with available tools, and add regression and boundary tests. Run checks, fix failures, and review the final diff. Clearly state what actually changed and what could not be verified.

## 2. Find and fix an intermittent bug

Reconstruct the timeline and state transitions for the intermittent failure. Inspect concurrency, retries, cache/state lifetimes, resource ownership, and error paths. Identify competing root-cause hypotheses and design a discriminating test. Implement the proven correction, add a regression test, and verify both the failing and normal paths.

## 3. Technical research with source validation

Research the technical question using accessible sources. Prefer primary documentation and release notes, record publication and event dates separately, and verify model/version names against current official docs. Separate source facts from inference. Translate the findings into a concrete implementation recommendation only after checking compatibility with the actual project.


## 4. Live-source technical decision with implementation plan

Answer a time-sensitive technical decision using the tools the current interface actually exposes. Search official release notes, API docs and issue trackers; compare publish dates with release/event dates; independently verify material claims. Treat social posts as leads, not proof. Convert confirmed requirements into a plan for the actual repository, inspect compatibility and implement if requested and tools permit. Cite consulted sources and separate facts, inference and unknowns.

