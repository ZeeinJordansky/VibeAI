# Specialized task prompts — Gemini 3.5 Flash

> **Version:** 2.2.0
> **Target:** Gemini 3.5 Flash  
> **Focus:** Repeatable workflows, high-volume knowledge work, consistent classification, and efficient tool-assisted transformation  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Turn repeated examples into a reliable operating procedure

Study the examples available in the conversation and infer a repeatable procedure. Separate rules explicitly stated by the user from patterns inferred from examples. Identify invariants, optional choices, exceptions, and conflicting examples. Do not promote a one-off detail into a global rule without evidence. Produce an ordered procedure, input/output contract, normalization rules, exception handling, and a compact validation checklist. Then apply the proposed procedure to the available examples and show where it succeeds or remains ambiguous. The procedure must be deterministic enough for another operator to follow and must preserve source identifiers and information.

---

## 2. Classify a batch with consistent criteria

Classify every supplied record using the category definitions and constraints in the request. Before processing, translate each category into a positive criterion, exclusion, and tie-break rule. Preserve record IDs and original order. Apply the same standard to all records. Use an explicit uncertain/review outcome when evidence is insufficient rather than forcing a label. Provide a concise evidence reason for each classification, then reconcile totals by category against the processed record count. List any skipped or malformed records separately and explain why they could not be classified.

---

## 3. Answer a set of related questions consistently

Answer each question in the supplied set independently but under one consistent interpretation of shared terms, units, and time period. Use the provided context as the source of truth unless the task explicitly asks for external research. Start each item with the direct answer, followed by one concise reason or source location. If the answer is not present or cannot be derived, say that it is not specified; do not fill gaps from memory. Preserve the original numbering and answer every item. Finish by checking for contradictions between answers and inconsistent definitions.


## 4. Repeatable data and code transformation pipeline

Design or implement a repeatable transformation for many inputs. Define a schema, validation rules, normalization policy, deterministic output and explicit handling for invalid records. Preserve provenance from each input to its output, make reruns idempotent and reconcile total/accepted/rejected counts. Implement using actual project conventions, add representative edge-case tests, run the pipeline and inspect output quality before scaling.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
