# Specialized task prompts — Gemini 3 Pro

> **Version:** 2.2.0
> **Target:** Gemini 3 Pro  
> **Focus:** Visual reasoning, screenshots, diagrams, charts, scanned pages, and structured document interpretation  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Forensic reading of a complex screenshot

Analyze the screenshot as visual evidence. First inventory visible regions, text, controls, overlays, clipping, and visual hierarchy. Then answer the user's question using only what is visible. For every important observation, identify its approximate screen region and quote visible labels exactly when legible. Separate observed UI state from inferred application behavior. Do not infer hidden backend state, responsive behavior, click results, or the identity or private traits of a person. If a label or icon is ambiguous, describe the ambiguity and the visual cue needed to resolve it. End with the strongest supported conclusion and a short list of what this screenshot cannot establish.

---

## 2. Validate a chart before interpreting it

Read the chart in a fixed order: title and subject; x/y axes and units; scale and baseline; legend and series mapping; date/category coverage; labels, annotations, and footnotes. Determine whether the display is truncated, normalized, logarithmic, stacked, or otherwise transformed. Only then describe trends and comparisons. Quote exact values only when printed; mark pixel-derived readings as estimates and use ranges when precision is limited. Check whether the visual conclusion changes under a reasonable alternate scale or denominator. Return the conclusion, evidence read from the chart, potential presentation traps, and limits of inference. Do not infer causation from co-movement.

---

## 3. Reconcile a diagram with supporting documents

Inspect the supplied diagram and related documents as one evidence set. Reconstruct the diagram's entities, boundaries, connectors, arrow directions, labels, and branching. Extract corresponding names, values, and relationships from the documents with page or section references. Build a crosswalk showing matches, mismatches, unsupported diagram elements, and document facts absent from the diagram. Preserve exact units and definitions. Distinguish an explicit relationship from a plausible interpretation. Finish with a corrected relationship inventory and the unresolved questions that prevent a definitive reconstruction.


## 4. Design-reference to responsive implementation

Implement a responsive interface from the supplied visual references. Extract layout hierarchy, spacing, typography, colors, assets and interaction states with reference anchors. Inspect the repository's existing design tokens, components, routes and conventions. Build real interactions and data wiring rather than a static replica. Validate multiple viewport sizes, keyboard accessibility, loading, empty and error states, and compare the rendered result with the reference. Record deviations that cannot be verified.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
