# Specialized task prompts — Gemini 3.1 Pro

> **Version:** 2.2.0
> **Target:** Gemini 3.1 Pro  
> **Focus:** Deep reasoning, long-context synthesis, advanced research, complex engineering, and multimodal evidence integration  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Research competing explanations

Investigate the question as a set of competing hypotheses rather than searching only for confirmation. Derive the principal claims and identify the evidence that would support or falsify each. Prefer primary research, official records, original datasets, and independent corroboration. Record source publication date separately from the date of the event or data period. Check definitions, sample, method, jurisdiction, and conflicts of interest. Compare evidence quality explicitly; do not treat repeated citations to one source as independent confirmation. Separate fact, inference, and speculation. Deliver a conclusion, hypothesis matrix, strongest counterevidence, confidence assessment, and the exact facts that remain unresolved. Never invent sources or citations.

---

## 2. Reconstruct a large repository's architecture

Reconstruct the repository architecture from implementation evidence. Start with repository instructions, manifests, build and test configuration, entry points, and major module boundaries. Trace at least one critical user flow end to end through control flow, state, data persistence, and external services. Identify interfaces, invariants, error paths, concurrency boundaries, and migration/deployment assumptions. Validate documentation against code rather than trusting folder names. Cite exact paths and symbols. Deliver an architecture map, flow narrative, dependency inventory, risk register, and list of areas not inspected. Do not present an inferred design as confirmed implementation.

---

## 3. Synthesize multimodal evidence into one finding

Treat the supplied documents, images, charts, audio, and video as separate evidence sources that may agree or conflict. Create an evidence register with source type, exact page/frame/timestamp or section, directly observable fact, and confidence. Normalize entity names only when the match is well supported. Compare claims across modalities and flag where a caption, transcript, chart, or document conflicts with the underlying media. Do not infer an event from an absent frame or a statement from an inaudible segment. Deliver a source-linked synthesis, contradiction table, strongest supported conclusion, and explicit unknowns.


## 4. Long-context technical program and codebase migration

Analyze a large repository and migration specification. Build a source map linking requirements to modules, public contracts, schemas, callers, tests and deployment components. Identify contradictions and migration invariants. Design compatibility stages, rollback conditions and test gates. Implement in dependency order using available tools, add cross-version tests and run integration checks. Keep a compact state ledger and verify critical source rather than relying on summaries.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
