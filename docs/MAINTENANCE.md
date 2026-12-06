# VibeAI documentation and model maintenance policy

**Policy version:** 2.2.0  
**Last reviewed:** 2026-12-06  
**Applies to:** every platform, model/product directory, system instruction, prompt library, catalog, workflow and shared standard.

## 1. Ownership

VibeAI documentation is maintained product material. Every model entry has an owner responsibility: maintainers must verify its identity, current availability, source evidence, capabilities, lifecycle and usage instructions. A documentation file is not considered maintained merely because it exists.

The central source of truth is [MODEL-REGISTRY.json](./MODEL-REGISTRY.json). Platform-level MAINTENANCE.md files define provider-specific source sets and workflows. Every substantive update must also appear in the relevant CHANGELOG.md.

## 2. Review cadence

- **Weekly automated validation:** required-file presence, registry consistency, relative links, metadata and freshness thresholds.
- **Every 30 days:** manually review official model pages, release notes, API docs, access restrictions, modalities, context and lifecycle status for each platform.
- **Within 7 days of a material provider announcement:** check model launch, renamed APIs, endpoint routing, access/region change, deprecation, retirement or license change.
- **At retirement date:** verify the actual provider state. Never assume a planned retirement happened on schedule.
- **Before every release:** run the full catalog validator and inspect all changed model/system/prompt files.

CI marks a registry record stale after 45 days. Thirty days is the normal review target; the 45-day threshold allows an operational buffer. A stale record must be updated or explicitly moved to a documented lifecycle state; simply changing the date without checking sources is not acceptable.

## 3. Required metadata

Every active or restricted model/product record must have exact provider-facing name, generation/family, target type, repository path, lifecycle status, last_verified date, official source URL and review interval. Include an API ID only when the exact ID is confirmed by current official documentation. Add access, license, replacement or deprecation notes when applicable.

Do not turn an announced roadmap item into a released model. Product modes such as Copilot Chat, Coding Agent and CLI are product targets, not separate underlying LLMs. API aliases can route to new revisions; preserve the distinction.

## 4. Model instruction maintenance

1. Recheck that the exact target exists and the stated use case matches official documentation.
2. Keep SYSTEM.md self-contained, actionable and capability-aware.
3. Preserve a full engineering workflow: repository discovery, root-cause analysis, design selection, complete integration, tests, iterative repair and final diff review.
4. Keep model-specific differences meaningful; do not globally replace differentiated instructions with identical text.
5. Keep PROMPTS.md scenarios independent, directly usable and materially distinct.
6. Reconcile README.md, family README, platform START-HERE/MODELS/CHANGELOG and registry.
7. Update version metadata and the platform changelog.
8. State whether the instruction was editorially reviewed, structurally checked or empirically tested.

Do not claim benchmark performance improvements unless a reproducible comparative evaluation supports that claim.

## 5. Lifecycle policy

Use one status consistently:
- **active:** officially documented and currently released;
- **preview:** published preview or limited early-access release;
- **restricted:** access requires approval or a gated program;
- **announced:** officially announced but not yet released;
- **deprecation-scheduled:** provider announced a future deprecation/retirement date;
- **deprecated:** provider is phasing out the target or recommends a replacement;
- **retired:** provider confirms the target is no longer available.

When a target is deprecated or retired, retain its directory, add a dated lifecycle notice and source, identify a replacement only when verified, update registry/catalog/changelog and explain migration. Never delete history merely to make the current list look shorter.

## 6. Source quality

Prefer primary sources: official model cards, release notes, API documentation, provider repositories and licensing pages. Record the date the source was checked. Distinguish publication date from launch/event date and from API rollout date. Use community posts as leads, not as the only evidence for a model launch or technical guarantee. Resolve conflicts by narrowing the claim instead of silently choosing a convenient source.

## 7. Release gate

Before a catalog update is accepted, every model directory must have README.md, SYSTEM.md and PROMPTS.md; every platform must have README.md, START-HERE.md, MODELS.md, CHANGELOG.md and MAINTENANCE.md; every model directory must occur exactly once in the registry; links and source dates must validate; new instructions must not contain unresolved placeholders or false capability claims; and changes must be recorded in the platform changelog.

Run: `python scripts/validate_catalog.py`.

## 8. Emergency updates

For provider incidents, key compromise, unsafe model behavior, license changes or urgent endpoint retirement, immediately mark affected records for review, add a dated notice, update use guidance and publish a focused changelog entry. Do not wait for the monthly cycle.