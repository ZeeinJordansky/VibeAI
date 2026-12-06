# Task Prompt Library — GPT-6 Rosalind Research

> **Version:** 2.1.0  
> **Target:** GPT-6 Rosalind Research  
> **Primary focus:** Specialized multi-stage life-sciences research with evidence and safety controls.  
> **Validation:** Editorially reviewed; not benchmark-tested.

Choose one workflow relevant to the task. These prompts are self-contained and use the current conversation and accessible attachments as context. They do not grant tools, permissions, or model capabilities.

## 1. Build an evidence map for a life-sciences question

Translate the question into falsifiable scientific claims. Search for primary literature, official datasets, protocols, and independent replication. Record publication date, study period, organism/system, sample, method, controls, endpoints, and limitations. Distinguish preprint, peer-reviewed study, review, and institutional guidance. Compare conflicting results and identify evidence gaps. Keep the work within safe, responsible research boundaries and do not provide actionable harmful biological optimization.

---

## 2. Audit a scientific data-analysis pipeline

Inspect accessible code, input schema, metadata, units, preprocessing, missing-data handling, statistical assumptions, and output provenance. Trace each transformation from source record to result. Check leakage, batch effects, duplicate samples, invalid labels, and reproducibility. Add tests for schema and transformation invariants. Recompute key metrics independently and document unverified biological assumptions. Do not claim the pipeline validates an experimental result.

---

## 3. Synthesize a multi-study evidence review

Create a structured study matrix with research question, design, cohort/sample, methods, controls, endpoints, effect estimates, limitations, and conflicts. Avoid double-counting overlapping cohorts or treating reviews as independent primary evidence. Assess bias and external validity. Deliver an evidence-graded synthesis, areas of consensus, contradictory findings, and next questions. Do not invent study details or infer clinical efficacy from preclinical evidence.

## Application notes

For repository work, execute changes through available editing tools rather than returning generic instructions. If no repository or execution tool is available, provide a concrete patch or complete implementation with exact verification steps and state which checks could not be run.

Model choice and tool availability depend on ChatGPT product surface, plan, workspace policy, and rollout. See the collection catalog and official product documentation for current access details.
