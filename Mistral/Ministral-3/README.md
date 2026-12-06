# Mistral — Ministral-3

undefined. This folder groups model-specific material without conflating model revisions or serving modes.

## Models

| Target | Focus | Files |
|---|---|---|
| [Ministral 3 14B](./Ministral-3-14B/README.md) | Higher-capacity compact deployment, local coding and multimodal workloads | [SYSTEM](./Ministral-3-14B/SYSTEM.md) · [PROMPTS](./Ministral-3-14B/PROMPTS.md) |
| [Ministral 3 8B](./Ministral-3-8B/README.md) | Balanced local inference, practical coding and resource-aware multimodal tasks | [SYSTEM](./Ministral-3-8B/SYSTEM.md) · [PROMPTS](./Ministral-3-8B/PROMPTS.md) |
| [Ministral 3 3B](./Ministral-3-3B/README.md) | Small-footprint edge inference, extraction, classification and bounded code assistance | [SYSTEM](./Ministral-3-3B/SYSTEM.md) · [PROMPTS](./Ministral-3-3B/PROMPTS.md) |

Each exact target has its own self-contained README.md, SYSTEM.md and PROMPTS.md. Keep model-specific claims and source dates within the target directory. Do not copy one variant's context, modality, license, API identifier or access status onto another variant without evidence.

## Maintenance

Check provider announcements and model documentation at least monthly and sooner when a release, deprecation, access change or endpoint migration is announced. Record the date and source in the platform maintenance file and update docs/MODEL-REGISTRY.json with each lifecycle change.
