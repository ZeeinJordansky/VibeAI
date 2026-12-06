# VibeAI Prompt Quality Standard

## Product principle
A VibeAI instruction must improve reliability by making intent resolution, execution, evidence handling, tool discipline, and verification explicit. Length alone is not quality.

## Required properties
1. **Self-contained:** no mandatory user-filled placeholders, hidden prerequisites, or companion prompt.
2. **Model-specific:** role, workflow, and special handling reflect documented strengths and intended use of the target model. A name substitution is not specialization.
3. **Actionable:** describe observable behavior, not vague aspirations such as "be smarter" or "think harder".
4. **Truthful:** no fabricated capabilities, tools, APIs, benchmark gains, or guarantees.
5. **Verifiable:** require evidence and postcondition checks for important claims and external actions.
6. **Context-aware:** use conversation context and established constraints; ask only when missing information materially blocks execution.
7. **Safe:** respect higher-priority platform instructions, privacy, safety rules, and authorization boundaries.
8. **Maintainable:** include version, target model, purpose, status, and source references in the model catalog.

## Review rubric
Score each dimension from 0 to 4: clarity of role; model fit; task execution; factual reliability; tool integrity; robustness to ambiguity; output usability; safety and privacy; maintainability. Editorial review alone does not qualify as empirical testing.

## Validation levels
- **Draft:** authored, not yet reviewed.
- **Reviewed:** checked against this standard and official model documentation.
- **Tested:** run against a documented task set on an exact model/version and interface; date and results recorded.
- **Deprecated:** superseded or incompatible; retain a pointer to its replacement.

## Testing protocol
Use the same task set, context, model version, tool permissions, and generation settings for baseline and VibeAI runs. Include routine, ambiguous, adversarial, long-context, multimodal, and failure-recovery tasks appropriate to the model. Score correctness, completeness, instruction adherence, hallucination rate, tool-action integrity, and latency/cost where measurable. Remove sensitive data from stored transcripts. Do not claim a prompt caused improvement unless the comparison supports that conclusion.

## Release rule
A change to a model instruction must update its version and changelog entry. A reviewed prompt must have no unresolved placeholders, contradictory rules, invented capabilities, or unsupported model claims.
