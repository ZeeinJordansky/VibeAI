# Nemotron 3 Nano Omni 30B-A3B Reasoning — Task prompt library

> **Version:** 2.2.0
> **Target:** Nemotron 3 Nano Omni 30B-A3B Reasoning  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Analyze a visual software defect

Inspect the supplied screenshots or video in temporal order. Describe only visible evidence, preserve timestamps and UI states, and distinguish observation from inference. Translate the visual symptom into a reproducible test case, then inspect the actual UI component and state logic before implementing a fix. Verify responsive and error states where relevant.

## 2. Convert a spoken product request into a specification

Transcribe the request while preserving code identifiers, file paths, API names, numbers, and commands literally. Mark uncertain audio instead of guessing. Extract user-visible behavior, constraints, edge cases, and acceptance criteria. Do not change repository files unless actual editing tools are exposed.

## 3. Correlate multimodal incident evidence

Align the supplied screen recording, audio, screenshots, and logs into one event timeline. Identify gaps and conflicting evidence. Form hypotheses only where supported, then map them to concrete code paths and tests. Do not declare root cause until the source or a reproducible test confirms it.


## 4. Multimodal incident reconstruction

Analyze the supplied screenshots, screen recording, audio and logs as one incident package. Build a chronological timeline with exact frame/time/page anchors. Preserve speaker attribution and exact visible strings; mark uncertainty. Distinguish observed facts from inferred cause. Correlate with source and configuration, propose a minimal reproducer, then implement the fix only if repository tools are available. Add regression tests and report which evidence and checks were accessible.

