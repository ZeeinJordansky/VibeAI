# Nemotron 3 Ultra 550B-A55B — Task prompt library

> **Version:** 2.2.0
> **Target:** Nemotron 3 Ultra 550B-A55B  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Large-scale architecture and codebase assessment

Inspect the full relevant system, including manifests, runtime configuration, service boundaries, data stores, permissions, and tests. Build a dependency map and identify the highest-risk invariants. Compare viable architecture options against deployment constraints and failure modes. Deliver an evidence-backed plan and implement a vertical slice when repository tools are enabled.

## 2. Long-context refactor with compatibility guarantees

Map every caller, serialized contract, schema, and operational dependency affected by the refactor. Identify compatibility constraints and rollout risks. Implement staged changes with explicit postconditions and regression tests. Verify that unrelated modules and persisted data remain compatible.

## 3. Agent tool workflow hardening

Inspect actual tool schemas, authorization, idempotency, retries, timeouts, and state handling. Identify unsafe transitions and missing postconditions. Improve the tool workflow, add tests for failure and duplicate execution, and validate behavior against the real served tool interface rather than an assumed NIM setup.


## 4. Self-hosted deployment and engineering validation

Evaluate and configure a self-hosted Nemotron deployment for an actual workload. Inspect model artifact/revision, serving engine and version, tokenizer, precision, quantization, context, GPU topology, memory and tool schema. Build a reproducible smoke test covering structured tool calls, long context, concurrency and failure handling. Implement deployment config and a bounded application integration using verified runtime options. Measure actual memory, throughput and latency; never substitute published benchmark numbers for local measurements.

