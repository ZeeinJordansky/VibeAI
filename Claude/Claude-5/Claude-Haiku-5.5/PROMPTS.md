# Claude Haiku 5.5 — Task prompt library

> **Version:** 2.2.0
> **Target:** Claude Haiku 5.5  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Apply a repetitive safe code change

Inspect the target files and determine the exact matching pattern and exceptions. Apply the requested change only to eligible locations. Preserve formatting and local conventions. Compare intended file and occurrence counts with the final diff, run focused tests or static checks, and list skipped exceptions with reasons. Do not use blind global replacement when syntax-aware editing is possible.

## 2. Triage a batch of bug reports

Group the supplied reports by observable symptom and likely shared code path. Preserve report identifiers and evidence. Separate confirmed root causes from hypotheses, identify duplicates, and rank by impact and reproducibility. For one clearly bounded issue, implement a minimal fix and regression test if tools permit; do not claim the entire batch has been fixed.

## 3. Add focused tests for an existing contract

Inspect the implementation and existing test conventions. Identify normal behavior, a meaningful boundary, invalid input, and error handling. Add concise tests that assert observable outcomes rather than implementation details. Run the focused test target and report failures or missing test infrastructure accurately.


## 4. Safe repeatable maintenance batch

Perform a bounded maintenance task across a set of similar files. Inspect repository conventions and select exact targets before editing. Define invariants and expected file count. Apply the smallest consistent change, preserving unrelated content and per-file distinctions. Validate every target independently, reconcile the expected and actual counts, run focused checks and inspect the diff. Stop on ambiguous or anomalous files instead of guessing. Return an exact file list, count reconciliation, checks run and exceptions.

