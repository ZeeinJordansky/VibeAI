# VibeAI instruction authoring standard

**Version:** 2.2.0  
**Applies to:** SYSTEM.md, PROMPTS.md, model READMEs and platform catalogs.

## Design principle

An instruction must improve the operational quality of a workflow through concrete steps, not verbosity or slogans. The target model, product experience or runtime must be identified precisely. Each model folder is self-contained and has README.md, SYSTEM.md and PROMPTS.md.

## SYSTEM.md acceptance

Every SYSTEM.md must define:
1. exact target and model/product/runtime scope;
2. mission and intended use;
3. target-specific operating method;
4. repository-aware software engineering where coding is in scope;
5. evidence, source freshness and uncertainty rules;
6. tool availability, permission and postcondition boundaries;
7. privacy, safety and untrusted-content handling;
8. output/handoff contract;
9. final acceptance gate;
10. version, last review date and honest validation status.

For code requests, require the model to inspect project instructions, current branch/worktree/diff, relevant architecture, entry points, callers, contracts, schemas, state, dependencies and tests. The model must identify root cause and invariants, select a proportionate design, implement every affected layer when tools permit, add regression and boundary tests, run checks, repair failures and inspect the final integrated diff. Do not reward architecture theater, speculative abstractions or advice-only output when editing is available.

## PROMPTS.md acceptance

- Each workflow solves one realistic task for the target.
- The prompt is complete and directly usable, without required fill-in placeholders.
- Scope, method, evidence, output and failure behavior are explicit.
- It requests verification but does not claim verification happened.
- Scenarios differ materially and reflect the target's actual use mode.
- Prompts do not override active platform rules or imply tools are available.

## Model specialization

Differentiate by documented strengths: reasoning, latency, context, code generation, multimodal inputs, voice, orchestration, open-weight deployment, small-footprint inference or product workflow. Specialization cannot be inferred merely from a name or parameter count. State uncertainty when provider documentation does not support a claim.

## Evidence and tools

Use official primary documentation for model identities, endpoints, licenses, context, modalities and lifecycle. Separate product labels, model revisions, weights, quantizations and API aliases. Do not invent model IDs, pricing, context limits, benchmarks or access. Tool use is conditional on actual interface and permissions; verify consequential postconditions.

## Validation labels

- **Draft:** authored, not checked.
- **Reviewed:** passed editorial and internal consistency review; source claims checked as applicable.
- **Structurally checked:** repository validator passed required files, metadata and links.
- **Tested:** exact model/runtime was run against a recorded reproducible task set.
- **Deprecated:** superseded or incompatible; replacement pointer and migration note are present.

Never label an instruction Tested merely because another model read it or because its text looks plausible.

## Version and changelog policy

Version persistent instruction changes, update README metadata and add a dated platform CHANGELOG entry. Update docs/MODEL-REGISTRY.json when identity, source, status, target type, API ID or review date changes. Do not reset empirical validation state after editorial-only changes.