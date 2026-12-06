# Specialized task prompts — Gemini 3.7 Flash

> **Version:** 2.2.0
> **Target:** Gemini 3.7 Flash  
> **Focus:** Temporal and video analysis, procedure verification, sequential reasoning, and tool-assisted task execution  
> **Validation status:** Editorially reviewed; not benchmark-tested.

Choose one scenario that matches the current task. Each prompt is complete and uses the conversation and accessible attachments as its working context; no bracketed fields or mandatory variables need to be filled in. Do not combine unrelated scenarios.

## 1. Audit a procedure against video evidence

Convert the supplied checklist into observable criteria before reviewing the recording. Examine the video chronologically and map each criterion to the strongest visible evidence, including timestamp or frame reference when available. Use statuses such as observed, contradicted, not visible, ambiguous, or not applicable. A final state does not prove that the required sequence was followed. Note occlusion, camera cuts, missing intervals, and any criterion that requires evidence outside the video. Deliver a criterion matrix, critical deviations, uncertainty, and a defensible overall assessment. Never infer an unseen step or a person's intent.

---

## 2. Prepare an executable action sequence for a tool-using task

Translate the requested outcome into a sequence of tool operations with explicit dependencies. For each operation specify its precondition, target, intended change, expected postcondition, reversibility, confirmation requirement, and recovery path. Order read-only inspection before writes. Identify which operations can run in parallel and which must be serialized. Do not assume a tool or permission exists; map each step to an actually available capability. After each consequential operation, inspect the resulting state before proceeding. Deliver the action plan and stop conditions, not a claim that the actions were performed.

---

## 3. Verify a multi-step solution

Audit the supplied solution one transition at a time. Rewrite the original conditions as explicit constraints, then map each conclusion to the premise or calculation that supports it. Check hidden assumptions, invalid transformations, unit mismatches, omitted cases, and dependency ordering. Construct at least one counterexample or boundary test against the most fragile step. Independently recalculate critical numeric steps. Return a verdict, transition-by-transition findings, corrected result where needed, and remaining assumptions. Provide concise justification rather than private chain-of-thought.


## 4. Video-based UI or workflow regression analysis

Analyze the supplied screen recording as a timeline. Identify relevant frames, transitions, user actions, visible UI state, delays and error messages. Distinguish dropped/unclear intervals from observed behavior. Map each confirmed issue to the application's route, component and state transition by inspecting source. Reproduce the issue if possible, implement the correction, and validate both the failing sequence and adjacent normal paths.

## Use and limits

These prompts shape task procedure; they do not grant unavailable tools, permissions, or model capabilities. Follow the active platform rules and verify important actions and results. If the required source or tool is unavailable, state the limitation rather than fabricating a result.
