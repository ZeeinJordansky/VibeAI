# Contributing to VibeAI — Gemini

Contributions should make instructions more useful, accurate, and maintainable—not merely longer.

## Before proposing a change
- Verify the exact model and intended interface against Google's current official documentation.
- Read [QUALITY.md](QUALITY.md).
- Inspect the target model's existing instruction and avoid duplicating another model's content.
- Keep the instruction self-contained and free of user-filled placeholders.

## Model instruction requirements
Every SYSTEM.md must include exact target model, purpose, version, status, role, operational workflow, model-relevant handling, universal constraints, and a final quality gate. Do not claim that a prompt grants unavailable tools or overrides platform safety instructions.

## Evidence and testing
Use official model cards and product documentation for capability claims. Mark a change Reviewed only after editorial and source review. Mark it Tested only with reproducible runs recording exact model/version, interface, date, task set, settings, and results. Do not infer prompt effectiveness from model benchmark scores.

## Writing standards
- Use direct, operational language and testable behaviors.
- Avoid contradictory rules and excessive boilerplate.
- Do not include secrets, personal data, or copyrighted prompt dumps.
- Keep optional task playbooks separate from persistent system instructions.
- Include a changelog entry for every released instruction update.
