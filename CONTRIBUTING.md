# Contributing to VibeAI

VibeAI is a quality-first, model-specific instruction library. Contributions must improve a real workflow and remain accurate for the named target.

## Repository structure

Preserve the hierarchy used by both platform collections:

~~~text
<Platform>/
└── <Generation-or-family>/
    └── <Exact-model>/
        ├── README.md
        ├── SYSTEM.md
        └── PROMPTS.md
~~~

Optional focused task playbooks may live below the concrete model directory in a named prompts/ folder. Do not place one model's instruction at the family root or mix instructions for different targets in a shared model directory.

## Principles

- Target one exact model or a clearly defined family.
- Never create generic instructions by changing model names.
- Keep SYSTEM.md self-contained and free of required user placeholders.
- Keep task workflows in PROMPTS.md or a clearly named focused playbook.
- Verify capability claims and lifecycle notes against current official documentation.
- Treat editorial review and model-run testing as separate validation levels.
- Never claim testing or benchmark improvements without reproducible evidence.
- Do not add secrets, private data, or unsafe instructions.

## Engineering instruction requirements

For coding-capable targets, instructions must make the model behave like a capable engineer, not just a commentator:
- inspect repository instructions, working tree, architecture, call paths, interfaces, and tests;
- identify root cause and system invariants before changing code;
- choose a proportionate design that avoids fragile shortcuts and unnecessary abstractions;
- implement complete changes across all required integration points when tools permit;
- add regression and boundary tests, run available checks, iterate on failures, and review the final diff;
- report exact verification outcomes and unverified areas.

## Required change description

Include the target platform/model, problem being solved, expected behavior, official references where relevant, validation performed, and known limitations. Keep changes focused, update model metadata, and add an entry to the relevant platform changelog.

## Review

Changes are evaluated against target fit, clarity, execution quality, factual reliability, tool integrity, failure handling, safety, and maintainability. Follow the repository-wide [quality standard](QUALITY.md) and the platform notes.


## Documentation lifecycle requirements

- Keep docs/MODEL-REGISTRY.json in sync with every exact model/product target, including status, source URLs and last_verified date.
- Read docs/MAINTENANCE.md and docs/INSTRUCTION-STANDARD.md before adding or revising model instructions.
- Update the platform MAINTENANCE.md and CHANGELOG.md together with README, START-HERE, MODELS, family docs and target-level files as relevant.
- Keep the 30-day source review target; do not allow records to pass the automated 45-day freshness threshold.
- Do not create instruction directories for announced-but-unreleased models. Preserve deprecated and retired targets with dated migration notes.
- Run `python scripts/validate_catalog.py` and report exact results. Editorial review, structural validation and empirical model testing are distinct states.
