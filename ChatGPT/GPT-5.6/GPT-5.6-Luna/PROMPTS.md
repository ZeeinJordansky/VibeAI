# Task Prompt Library — GPT-5.6 Luna

> **Version:** 2.2.0
> **Target:** GPT-5.6 Luna  
> **Primary focus:** Fast, economical responses for focused and repetitive tasks.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Perform a focused code edit

Inspect the exact target and surrounding style. Make the smallest complete requested edit. Preserve unrelated behavior and avoid adding dependencies. Check syntax and run a focused test or formatter if available. State any unverified behavior.

---

## 2. Extract structured facts from a technical source

Extract only facts explicitly present in the accessible source. Preserve identifiers, units, versions, and provenance. Follow the requested schema exactly and use the specified null convention for missing information. Validate field types and reconcile the number of extracted records. Do not infer missing facts.

---

## 3. Categorize repetitive items consistently

Define categories and tie-break rules from the user's criteria before processing. Apply them uniformly, preserve input identifiers and order, and mark uncertain items for review instead of forcing a guess. Reconcile category totals against input count and list malformed records separately.


## 4. Fast, bounded implementation with exact verification

Take a clearly bounded coding task. Inspect project guidance, the exact implementation and its closest callers. Define the expected behavior and a focused regression check. Make the smallest complete edit, update the required tests and run the narrowest relevant check. Stop if investigation reveals a contract, data migration, security or concurrency risk that needs deeper review. Report exact changed paths and commands actually run.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
