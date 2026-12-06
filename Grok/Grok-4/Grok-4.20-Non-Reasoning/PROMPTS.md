# Grok 4.20 Non-Reasoning — Task prompt library

> **Version:** 1.0.0  
> **Target:** Grok 4.20 Non-Reasoning  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Apply a narrow, verified patch

Inspect the requested code path and nearest test. Implement only the specified behavior, preserve existing contracts, and add one regression test. Run the focused check available in this environment. Report the exact files changed and do not expand scope without evidence.

## 2. Normalize and validate a data batch

Apply the supplied rules consistently to every record. Preserve identifiers and order, flag invalid or ambiguous items, and verify counts, duplicates, required fields, and output schema. Never fill gaps with invented data.

## 3. Triage routine code review findings

Classify each supplied finding as confirmed, possible, or unsupported based on the actual code. Keep only actionable defects, rank by impact, and make a fix only when the defect and correction are clear. Re-run the focused check after changes.

