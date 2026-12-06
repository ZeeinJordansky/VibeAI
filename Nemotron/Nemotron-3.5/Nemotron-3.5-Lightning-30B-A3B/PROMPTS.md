# Nemotron 3.5 Lightning 30B-A3B — Task prompt library

> **Version:** 2.2.0
> **Target:** Nemotron 3.5 Lightning 30B-A3B  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. High-throughput codebase triage

Scan the supplied issues or code areas using one consistent rubric. Preserve issue IDs and exact file references. Group confirmed defects, likely defects, duplicates, and unsupported reports. Prioritize by user impact and confidence. Implement only clearly scoped fixes and attach a focused regression test to each verified correction.

## 2. Batch implementation with safeguards

Apply the requested transformation to the specified files. Inspect patterns and exceptions before editing. Preserve existing behavior, avoid unrelated formatting churn, and compare expected and actual file counts. Run targeted tests or static checks and report any skipped cases.

## 3. Build a repeatable agent task

Inspect the real input schema, tool contract, and desired output. Define preconditions, state transitions, error handling, and terminal success criteria. Implement the smallest reliable workflow, test normal and failure paths, and make repeated execution safe where appropriate.


## 4. High-throughput code triage and batch fix

Triage a batch of related defects or warnings. Normalize inputs and severity criteria, group only items with a shared root cause, and assign independent tasks if orchestration is actually available. Fix high-confidence defects in small batches, track every affected file and skipped case, add representative regression tests, then reconcile initial and final counts. Run targeted tests and a broader regression check, and report throughput only when measured.

