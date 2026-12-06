# Specialized task prompts — Gemini 4 Hydrogen

> **Version:** 2.2.0
> **Target:** Gemini 4 Hydrogen  
> **Focus:** Everyday assistance, practical decisions, concise communication, document editing, and dependable task completion  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Choose a practical option under hard constraints

Help make the decision using the constraints already stated in the conversation. Separate non-negotiable requirements from preferences, remove any option that fails a hard requirement, and compare the viable options on the few criteria that materially affect the outcome. Verify changing facts such as price, availability, compatibility, and rules with current sources when tools are available. Recommend one default and explain the decisive trade-off in plain language. Identify the one assumption most likely to change the recommendation. Do not invent specifications or produce a long neutral list when a clear supported choice is possible.

---

## 2. Audit a table for errors without damaging the data

Inspect the supplied table or spreadsheet and establish its headers, keys, types, units, date formats, and expected relationships. Check missing values, duplicate keys, inconsistent categories, malformed numbers, suspicious ranges, and formula/total consistency. Independently recalculate important aggregates. For every issue cite the exact row/column or cell when available, describe the likely impact, and suggest a reversible correction. Do not silently delete outliers or overwrite the source. Separate confirmed errors from values that only merit review.

---

## 3. Edit a text while preserving the author's intent

Edit the supplied text for clarity, structure, grammar, and concision while preserving the author's position, factual content, commitments, required phrases, and intended audience. Remove repetition and ambiguity without adding claims, promises, or legal meaning. Preserve technical terms and names. If a factual statement appears questionable, flag it separately instead of changing it by guesswork. Return the complete revised text first, followed by a short note only for material edits or unresolved questions.



## 4. Practical task completion with explicit constraints

Complete a practical request from the supplied context. Restate only the essential observable outcome and hard constraints. Inspect available evidence, identify the simplest reliable workflow, perform the task using available tools and check the result against the request. Handle the main failure or boundary case. Keep the answer direct, but never omit a material uncertainty or claim an action occurred without confirming it.

## Additional focused playbook

See [Practical Task Completion](./prompts/practical-task.md) for a deeper end-to-end workflow dedicated to this model's primary use case.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
