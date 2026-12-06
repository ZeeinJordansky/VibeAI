# GitHubCopilot maintenance

**Last reviewed:** 2026-12-06  
**Cadence:** 30-day source review; immediate review on new release, API alias change, access change, license change or retirement announcement.

## Review checklist

1. Verify model/product names and exact family from official primary sources.
2. Confirm active, preview, restricted, announced, deprecated or retired status.
3. Check endpoint aliases, SDK compatibility, context behavior, modality and tool schema on the actual serving surface.
4. For open weights, review the exact license, use restrictions, access gates and redistribution terms.
5. For product surfaces, verify the current user workflow, permissions, available modes and model-picker behavior.
6. Update MODELS.md, START-HERE.md, model README/SYSTEM/PROMPTS, the central model registry and this platform changelog together.
7. Run python scripts/validate_catalog.py; record source URLs, dates, uncertainty and real test results.

Do not claim benchmark-tested unless a reproducible task set was actually run on the named runtime. Preserve deprecated/retired instructions for historical users and document replacements rather than deleting folders.
