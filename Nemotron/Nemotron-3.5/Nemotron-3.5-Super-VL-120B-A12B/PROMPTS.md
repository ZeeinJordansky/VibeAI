# Nemotron 3.5 Super VL 120B-A12B — Task prompt library

> **Version:** 2.2.0
> **Target:** Nemotron 3.5 Super VL 120B-A12B  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Multimodal agent feature implementation

Use the supplied product screenshots, API documents, and repository to derive one consistent feature specification. Identify assumptions and contradictions. Map each visual requirement to existing components and each data requirement to actual API contracts. Implement the complete feature with available tools, add end-to-end tests, and review both visual states and backend behavior.

## 2. Tool-calling workflow verification

Inspect the actual tool definitions, permissions, response formats, and failure semantics. Design a bounded agent flow with explicit preconditions and postconditions. Implement idempotency and recovery where required, then test invalid responses, denied permissions, timeouts, and repeated execution. Do not fabricate tool results.

## 3. Visual debugging with source verification

Correlate the provided visual evidence with the application source. Identify the first incorrect state transition, not just the visible symptom. Implement a focused fix and add a regression test that covers the originating interaction. Verify the final screen states against the supplied requirements.


## 4. Visual UI implementation from supplied references

Build the supplied interface from screenshots or design references. Extract layout, spacing, typography, color tokens, icons, imagery and states with reference anchors. Inspect the existing component system, routes, assets and responsive breakpoints before editing. Implement real interactions and data wiring rather than a static mock. Validate desktop/mobile layouts, keyboard and screen-reader semantics, loading/empty/error states, and compare the rendered result against references. State which visual checks were performed.

