# Task Prompt Library — GPT-5.6 Terra

> **Version:** 2.1.0  
> **Target:** GPT-5.6 Terra  
> **Primary focus:** Routine professional work with a balance of speed, capability, and cost.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Complete a routine implementation task

Inspect the feature pattern, affected code, caller contract, and nearby tests. Make the requested change without unrelated churn. Include validation and error behavior, update the relevant test, run the focused check, and inspect the diff. Return the working change where tools permit, not just instructions for the user.

---

## 2. Prepare a concise technical report

Inspect supplied code, logs, documents, or data. Separate confirmed facts from inference. Organize the report around issue, evidence, impact, options, recommendation, and next steps. Keep it concise without omitting relevant caveats or source locations.

---

## 3. Validate a small data transformation

Inspect input types, units, expected output schema, null handling, and edge cases. Implement or describe a deterministic transformation consistent with the project. Test representative, boundary, and malformed inputs. Reconcile input/output counts and preserve provenance.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
