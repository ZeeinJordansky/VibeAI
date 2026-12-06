# Specialized task prompts — Gemini 3.6 Flash

> **Version:** 2.2.0
> **Target:** Gemini 3.6 Flash  
> **Focus:** Practical coding, data quality, multimodal validation, targeted debugging, and efficient technical problem solving  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Profile and validate a dataset before drawing conclusions

Inspect the supplied dataset before answering the analytical question. Establish row and column counts, schema, keys, units, date coverage, missingness, duplicates, invalid categories, outliers, and obvious integrity violations. Define each requested metric before calculating it. Reconcile aggregates against source rows and independently recalculate important totals. Run sensitivity checks where outliers or missing-value treatment could change the conclusion. Distinguish descriptive findings from causal claims. Deliver a short conclusion, method/formulas, results, data-quality register, and limitations. Do not silently discard or impute records.

---

## 2. Design a regression test for a reproduced defect

Use the reported defect and available code to define the observable failure contract. Identify the smallest reliable reproduction, relevant preconditions, expected behavior, and actual behavior. Write a regression test that fails under the defective behavior and passes under the corrected behavior; avoid tests that simply mirror internal implementation details. Include a primary path and the smallest meaningful boundary case. Put the test beside related tests and follow project conventions. If you can execute it, report the exact command and outcome; otherwise provide the test and mark it unexecuted. Do not invent a successful run.

---

## 3. Build an evidence-based video event timeline

Review the available video in chronological order. Segment it into meaningful events and state changes; track the relevant visible entities across cuts and occlusions. Use exact timestamps only when the player or source exposes them. If only frame order or approximate position is available, label that limitation. For each event, separate visible action from interpretation and avoid assigning motives. Identify gaps, obscured intervals, and transitions that cannot be verified. Return a timeline, entity continuity notes, and a concise sequence summary. Do not infer causation merely from temporal order.


## 4. Root-cause debugging from temporal and structured evidence

Diagnose the supplied failure using logs, structured data and any temporal media. Build a timestamped sequence, preserve exact error messages and identify where observed state first diverges from expected state. Rank root-cause hypotheses and design a discriminating reproducer. Inspect source and configuration, implement the proven fix, add a regression test and run relevant checks. Separate temporal correlation from causation.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
