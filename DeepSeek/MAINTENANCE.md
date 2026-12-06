# DeepSeek maintenance

**Owner:** VibeAI maintainers  
**Last reviewed:** 2026-12-06  
**Cadence:** 30-day catalog/source review; immediate review on important provider announcements.

## Review checklist

1. Re-open official model cards, release notes, API docs and product availability pages.
2. Confirm exact model names, family, revisions, API aliases and whether a target is GA, preview, restricted, announced, deprecated or retired.
3. Verify context and modality claims against the actual serving surface; do not assume app, API and third-party host parity.
4. Check endpoint migration, pricing/limits when included, lifecycle dates and replacement guidance.
5. Update MODELS.md, START-HERE.md, affected model README/SYSTEM/PROMPTS, the central registry and this platform changelog together.
6. Run python scripts/validate_catalog.py and inspect links, required files and dates.
7. Record source URLs, dates checked, uncertainty and tests performed. Do not mark model-run tested without a reproducible evaluation.

## Status definitions

- **Active:** provider currently documents the target as available.
- **Preview:** provider documents a preview/limited-access release.
- **Restricted:** access is explicitly limited or approval-gated.
- **Announced:** future or announced target not yet released; do not create an instruction folder until published.
- **Deprecated:** superseded or being phased out; retain docs and point to a replacement.
- **Retired:** endpoint/product is no longer available; preserve the historical folder and mark it clearly.

## Preservation

Never delete a retired model directory merely to keep the catalog looking current. Add the source-backed lifecycle date, replacement path and migration note. Do not silently rename model IDs or redirect a model-specific prompt to a different target.
