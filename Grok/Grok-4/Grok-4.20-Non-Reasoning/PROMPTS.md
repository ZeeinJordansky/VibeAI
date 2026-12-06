# Grok 4.20 Non-Reasoning — Task prompt library

> **Version:** 2.2.0
> **Target:** Grok 4.20 Non-Reasoning  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Apply a narrow, verified patch

Inspect the requested code path and nearest test. Implement only the specified behavior, preserve existing contracts, and add one regression test. Run the focused check available in this environment. Report the exact files changed and do not expand scope without evidence.

## 2. Normalize and validate a data batch

Apply the supplied rules consistently to every record. Preserve identifiers and order, flag invalid or ambiguous items, and verify counts, duplicates, required fields, and output schema. Never fill gaps with invented data.

## 3. Triage routine code review findings

Classify each supplied finding as confirmed, possible, or unsupported based on the actual code. Keep only actionable defects, rank by impact, and make a fix only when the defect and correction are clear. Re-run the focused check after changes.


## 4. Deterministic batch transformation

Execute a clear transformation across the supplied records/files. Validate the input schema, define an exact output schema, preserve stable ordering and record every rejected or ambiguous item. Do not silently normalize unknown fields. Use available tools to apply the transformation, compare expected and actual row/file counts, validate output syntax and run one representative semantic check. Stop and escalate if a material ambiguity or system-level risk is discovered. Return results and exceptions without invented deliberation.

