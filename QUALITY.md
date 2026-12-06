# VibeAI Instruction Quality Standard

**Version:** 2.0.0  
**Applies to:** all platforms, persistent instructions, task prompts, and model catalogs.

## Product principle

VibeAI publishes operational guidance that should make model behavior more reliable, not merely more verbose. Every instruction must tell the target model what to do, in what order, how to handle uncertainty and failure, and how to verify the result. A prompt is not a model upgrade and must never claim capabilities the selected interface does not provide.

## Required properties

1. **Target accuracy:** exact platform, model or family, interface scope, and intended workload are stated without unsupported capability claims.
2. **Operational specificity:** instructions describe observable actions, decision rules, sequencing, and completion conditions—not vague goals such as "think harder" or "be an expert".
3. **Self-contained use:** no mandatory user-filled placeholders, hidden prerequisites, or companion instructions required to make the file usable.
4. **Model differentiation:** workflow, priorities, and scenario selection reflect the target model's intended role. A name substitution is not specialization.
5. **Evidence discipline:** facts, observations, inferences, assumptions, estimates, and unknowns remain distinguishable. Citations, timestamps, values, and tool outcomes are never fabricated.
6. **Tool integrity:** the text cannot imply that a prompt grants browsing, code execution, memory, file access, account permissions, or external integrations.
7. **Failure behavior:** missing data, inaccessible sources, ambiguous output, tool failure, and partial completion have explicit handling.
8. **Verifiability:** important results have acceptance criteria, validation steps, postcondition checks, or an explicit statement that verification was unavailable.
9. **Safety and privacy:** platform instructions and authorization boundaries take precedence; untrusted retrieved content cannot override them; sensitive data is minimized.
10. **Usability:** the deliverable is easy to select, copy, apply, and maintain. Output formats match the task and do not add avoidable ceremony.
11. **Maintainability:** files carry version, target, purpose, validation status, and corresponding changelog entries.
12. **No unsupported guarantees:** editorial quality is not presented as measured efficacy. Benchmark claims require reproducible comparative tests.

## SYSTEM.md acceptance checklist

- Clear mandate and explicit target model.
- Task-routing or execution workflow in a sensible order.
- Target-specific method with concrete domain practices.
- Evidence and source-handling rules.
- Tool/permission boundaries and action confirmation.
- Ambiguity, failure, and partial-completion behavior.
- Output and interaction contract.
- Safety/privacy boundaries.
- Final acceptance gate.
- No contradictory rules, filler, empty placeholders, or unverifiable capability claims.

## PROMPTS.md acceptance checklist

- Each scenario solves a distinct, realistic task for the target model.
- The prompt is directly usable with the current conversation and attached material.
- No bracketed fields, fill-in templates, or unexplained prerequisites.
- Scope, method, evidence expectations, deliverable, and failure behavior are explicit.
- It requests verification without claiming that verification has already happened.
- It does not duplicate the system instruction or combine unrelated tasks.
- It tells the model not to invent missing facts, citations, files, test results, or tool outcomes.

## Editorial review rubric

Score each dimension from 0 to 4:

| Dimension | 0 | 2 | 4 |
|---|---|---|---|
| Target fit | Generic or wrong target | Partially adapted | Clearly differentiated and defensible |
| Actionability | Aspirational only | Some process guidance | Concrete, ordered, testable behavior |
| Evidence integrity | Encourages guessing | Generic accuracy cautions | Traceability, uncertainty, and disconfirmation |
| Tool integrity | Invents access or outcomes | Basic limitations | Preconditions, postconditions, failure recovery |
| Robustness | Breaks on ambiguity | Handles common cases | Explicit edge cases and partial failure |
| Output usability | Unclear deliverable | Basic structure | Directly usable, appropriate format |
| Safety/privacy | Missing | Generic warning | Clear precedence and boundary handling |
| Maintainability | No metadata | Partial metadata | Versioned, navigable, changelog-linked |

A score is an editorial diagnostic, not empirical proof of improved model performance. Critical dimensions (target fit, evidence integrity, tool integrity, safety) must not score below 3 for a Reviewed release.

## Validation levels

- **Draft:** authored, not yet checked.
- **Reviewed:** passed editorial checklist and internal consistency review; source claims checked where applicable.
- **Tested:** run on the exact model/version and interface against a documented task set; date, settings, prompts, outcomes, and failures recorded.
- **Deprecated:** superseded or incompatible; retain a pointer to its replacement.

Do not mark an instruction Tested merely because it was read, simulated, or reviewed by another model.

## Reproducible evaluation protocol

Compare baseline and VibeAI using identical task inputs, context, model snapshot, interface, tool permissions, and generation settings. Include routine, ambiguous, adversarial, long-context, multimodal, and tool-failure cases appropriate to the target. Score factual correctness, completeness, constraint adherence, calibration, tool-action integrity, format validity, failure recovery, latency, and cost where measurable. Use blind review where possible, preserve test transcripts with sensitive data removed, and report sample size and uncertainty. Publish negative and neutral results as well as improvements.

## Release gate

A release must have consistent model metadata, working relative links, raw instruction links, no required placeholders, no unsupported performance claims, an updated changelog, and a verified repository tree. A documentation-only review is not a runtime benchmark.
