# Grok 4.5 — Task prompt library

> **Version:** 2.2.0
> **Target:** Grok 4.5  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Maintain an existing codebase safely

Map the local conventions and current behavior before changing code. Identify the smallest complete correction, preserve public contracts, and avoid unrelated refactors. Add a regression test, run the focused checks available in this environment, and list any checks the endpoint cannot execute.

## 2. Audit dependency and compatibility drift

Inspect manifests, lockfiles, runtime constraints, and usages of the dependency. Verify current upstream documentation and changelog where browsing is available. Identify breaking changes and transitive impacts, implement a bounded upgrade only if requested, and test affected integration points.

## 3. Turn a technical brief into a delivery plan

Translate the supplied brief into explicit user-visible behavior, non-functional constraints, affected components, acceptance tests, and rollout risks. Flag contradictions and unknowns. Keep the plan actionable and avoid inventing repository paths before inspecting the repository.


## 4. Source-verified technical migration

Plan a bounded migration using current official documentation and the project's pinned dependency/runtime versions. Verify renamed APIs, removed flags, version compatibility and migration behavior from primary sources. Map affected call sites and configuration. Implement the migration without changing unrelated behavior, add compatibility/regression coverage, run build and tests, and inspect the final diff. Separate documented facts from assumptions and identify any endpoint-specific uncertainty.

