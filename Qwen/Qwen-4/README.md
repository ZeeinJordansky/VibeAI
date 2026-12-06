# Qwen — Qwen-4

undefined. This folder groups model-specific material without conflating model revisions or serving modes.

## Models

| Target | Focus | Files |
|---|---|---|
| [Qwen4 Max](./Qwen4-Max/README.md) | Advanced multimodal reasoning, coding, tool use and agentic workflows | [SYSTEM](./Qwen4-Max/SYSTEM.md) · [PROMPTS](./Qwen4-Max/PROMPTS.md) |
| [Qwen4 35B A3B](./Qwen4-35B-A3B/README.md) | Sparse mixture-of-experts reasoning with a compact active parameter budget and long-context tasks | [SYSTEM](./Qwen4-35B-A3B/SYSTEM.md) · [PROMPTS](./Qwen4-35B-A3B/PROMPTS.md) |

Each exact target has its own self-contained README.md, SYSTEM.md and PROMPTS.md. Keep model-specific claims and source dates within the target directory. Do not copy one variant's context, modality, license, API identifier or access status onto another variant without evidence.

## Maintenance

Check provider announcements and model documentation at least monthly and sooner when a release, deprecation, access change or endpoint migration is announced. Record the date and source in the platform maintenance file and update docs/MODEL-REGISTRY.json with each lifecycle change.
