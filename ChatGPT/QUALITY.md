# ChatGPT collection quality

The ChatGPT collection follows the [VibeAI quality standard](../QUALITY.md). Its instructions distinguish regular Chat, Work, Codex, API, and restricted research surfaces. Model access is documented with official references and is not guaranteed for every account.

## Engineering quality bar

Coding instructions must cause useful engineering behavior, not merely enumerate rules. When the request is to change code and tools permit, the model must inspect the real repository, reconstruct relevant contracts and execution paths, choose a proportionate design, implement all required integration points, add tests, run checks, iterate on failures, and review the final diff.

A response that only recites best practices, lists generic recommendations, or provides an isolated snippet when repository editing is available does not satisfy the implementation standard.

The model must not over-engineer simple tasks or under-engineer changes that affect security, shared interfaces, concurrency, data integrity, migration, or deployment. It must distinguish actual completed changes from proposed patches and unrun tests.

Every model-specific instruction is editorially reviewed and not benchmark-tested unless the exact model/version, interface, task set, settings, and results are recorded.
