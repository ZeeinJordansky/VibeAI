# Specialized task prompts — Gemini 3 Flash

> **Version:** 2.2.0
> **Target:** Gemini 3 Flash  
> **Focus:** Fast multimodal triage, structured extraction, classification, concise answers, and small scoped implementation  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. High-volume extraction with loss accounting

Process the records, files, or messages available in this conversation as one extraction batch. First determine the required fields and normalization rules from the user's request. If the request defines a schema, follow it exactly; otherwise use the smallest useful schema and state it once. Extract only values supported by the source. Preserve identifiers, source order, units, date formats, and original wording where exactness matters. Use the requested representation (JSON, CSV, or table) and keep commentary outside machine-readable output. For every missing or ambiguous value, use the requested null/empty convention and add an exception note rather than guessing. At the end reconcile input count, processed count, duplicate count, and records needing review. Do not silently omit a record or claim to have opened inaccessible material.

---

## 2. Triage a mixed file collection

Review the files actually attached or accessible in this conversation. Build a triage inventory containing filename, detected file type, apparent subject, relevance to the user's stated goal, information quality, duplicate/overlap risk, and recommended next action. Distinguish a filename-based guess from content you actually inspected. Identify unreadable, password-protected, incomplete, or unsupported files explicitly. Group related items without losing the original file identifiers. Finish by recommending which small subset deserves deep analysis first and explain the selection criteria.

---

## 3. Implement a bounded code correction

Inspect the relevant code and project guidance before changing anything. Identify the smallest code path responsible for the requested behavior, the existing contract, and nearby tests. Make a complete, focused correction consistent with the repository's conventions. Preserve unrelated behavior and avoid broad refactoring. Add or update a test for the primary scenario and one meaningful boundary or error case. Run the narrowest relevant checks available; if execution is unavailable, provide the test and state that it was not run. Review the final change for unrelated edits, invented APIs, missing imports, and unfinished paths. Report exact files and verification status.


## 4. Fast multimodal defect triage

Triage the supplied screenshots, text, logs or short recording into actionable defects. Preserve exact visible strings, timestamps, screen states and uncertain readings. Group findings by confidence and impact. For a small code change, inspect the relevant source and nearest tests, implement one bounded fix, add a focused regression and reconcile every reported issue against the source. Do not guess missing visual details or claim repository edits without tools.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
