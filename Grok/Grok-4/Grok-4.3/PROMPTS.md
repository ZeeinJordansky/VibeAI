# Grok 4.3 — Task prompt library

> **Version:** 1.0.0  
> **Target:** Grok 4.3  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Large-codebase impact analysis

Inspect the complete relevant subsystem and build a map of entry points, contracts, data ownership, and downstream callers. Identify every component that the requested change may affect. Distinguish confirmed dependencies from possible ones, then produce a prioritized implementation sequence and acceptance tests. Implement only after the actual scope is established.

## 2. Plan a staged breaking-change migration

Identify the old and new contracts, compatibility window, data conversion, rollout order, dual-read/write requirements, and rollback. Validate the plan against actual manifests, schemas, API consumers, and tests. Implement migration stages with explicit postconditions and regression coverage. Do not skip intermediate compatibility safeguards.

## 3. Synthesize a large specification into code changes

Extract requirements and contradictions from the supplied documents. Map each requirement to an existing component or a clearly identified new boundary. Preserve source references, define measurable acceptance criteria, implement the required changes, and test both requirement coverage and negative cases.

