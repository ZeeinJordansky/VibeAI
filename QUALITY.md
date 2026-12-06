# VibeAI Instruction Quality Standard

**Version:** 2.2.0  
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

## Software engineering acceptance standard

Coding instructions must require engineering judgment and concrete delivery, not merely recite best practices.

- **Repository understanding:** inspect project instructions, branch/worktree state, architecture, call sites, contracts, dependencies, configuration, and tests.
- **Root-cause reasoning:** trace behavior end to end and identify the first meaningful failure. Do not patch symptoms without checking upstream/downstream impact.
- **Proportionate design:** choose a solution that fits the system's actual requirements and expected scale. Avoid fragile shortcuts and unnecessary overengineering.
- **Complete integration:** change every required layer—interfaces, domain logic, persistence, configuration, migrations, callers, tests, and documentation—as appropriate.
- **Correctness and resilience:** consider validation, error paths, data integrity, concurrency, retries, resource lifecycle, compatibility, security, and recovery.
- **Test strategy:** add tests for normal behavior, meaningful boundaries, invalid input, regressions, and cross-component contracts.
- **Iterative verification:** run available tests, builds, type checks, and static analysis; inspect failures, fix them, and re-run.
- **Diff review:** inspect for unrelated edits, secrets, incomplete flows, missing imports, unsafe defaults, and compatibility regressions.
- **Execution over advice:** when editing tools are available and implementation is requested, modify actual project files rather than returning only a checklist, tutorial, or isolated snippet.
- **Honest completion:** never claim a patch was applied or tests passed unless confirmed by the environment.

A high-quality engineering instruction must avoid both under-engineering and over-engineering. It should make the model more capable at understanding and changing real systems, not simply more verbose.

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
| Engineering execution | Advice-only | Partial implementation discipline | Complete repository-aware implementation and verification |
| Maintainability | No metadata | Partial metadata | Versioned, navigable, changelog-linked |

A score is an editorial diagnostic, not empirical proof of improved model performance. Critical dimensions (target fit, evidence integrity, tool integrity, safety, and engineering execution for coding targets) must not score below 3 for a Reviewed release.

## Validation levels

- **Draft:** authored, not yet checked.
- **Reviewed:** passed editorial checklist and internal consistency review; source claims checked where applicable.
- **Tested:** run on the exact model/version and interface against a documented task set; date, settings, prompts, outcomes, and failures recorded.
- **Deprecated:** superseded or incompatible; retain a pointer to its replacement.

Do not mark an instruction Tested merely because it was read, simulated, or reviewed by another model.

## Reproducible evaluation protocol

Compare baseline and VibeAI using identical task inputs, context, model snapshot, interface, tool permissions, and generation settings. Include routine, ambiguous, adversarial, long-context, multimodal, coding, tool-failure, and recovery tasks appropriate to the target. Score factual correctness, completeness, constraint adherence, calibration, implementation correctness, test quality, tool-action integrity, format validity, failure recovery, latency, and cost where measurable. Use blind review where possible, preserve test transcripts with sensitive data removed, and report sample size and uncertainty. Publish neutral and negative results as well as improvements.

## Release gate

A release must have consistent model metadata, working relative links, raw instruction links, no required placeholders, no unsupported performance claims, an updated changelog, and a verified repository tree. A documentation-only review is not a runtime benchmark.


## Documentation lifecycle and maintenance

Every model entry is tracked in [docs/MODEL-REGISTRY.json](docs/MODEL-REGISTRY.json). Review official provider sources every 30 days and after material announcements. CI reports records stale after 45 days, checks required files, validates local Markdown links and ensures each exact target is registered. See [docs/MAINTENANCE.md](docs/MAINTENANCE.md) and [docs/INSTRUCTION-STANDARD.md](docs/INSTRUCTION-STANDARD.md).

A catalog is not complete unless model identity, status, last-reviewed date and official source links are recorded. Distinguish released, preview, restricted, announced, deprecation-scheduled, deprecated and retired states. Preserve history and migration guidance for retired targets. Product modes and API aliases must not be presented as separate underlying models without evidence.

## Structural validation

Run `python scripts/validate_catalog.py` before publishing. The same validator runs weekly and on catalog-changing pushes and pull requests. Structural validation is not empirical model testing; never label a prompt Tested unless the exact model/runtime has been run against a reproducible task set.
