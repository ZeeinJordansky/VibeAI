# Nemotron 3 Ultra 550B-A55B

**Generation:** Nemotron-3  
**Role:** Large open-weight reasoning and agentic model for demanding long-context work.  
**Primary focus:** Complex coding, planning, tool calling, large context analysis, and high-capability self-hosted or hosted inference.  
**Access:** Downloadable open model and supported NVIDIA NIM endpoint; infrastructure and serving requirements are substantial.  
**Published model/API name:** nemotron-3-ultra-550b-a55b  
**Documented context:** 1M tokens in the NVIDIA model listing  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

A large open-weight target for deep agentic reasoning and codebase-scale analysis; not a lightweight local model.

Treat the deployment as a real system with its own tokenizer, context limit, quantization, sampling, tool schema, and hardware constraints. Do not assume the NIM or local endpoint behaves exactly like a reference configuration. For software work, inspect repository source and deployment-specific tool wiring, then plan and implement against actual interfaces. Use the model's long context to reason across large subsystems while preserving file-level evidence and focused test coverage.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3/Nemotron-3-Ultra-550B-A55B/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3/Nemotron-3-Ultra-550B-A55B/PROMPTS.md)

## Official source

[https://build.nvidia.com/models?q=nvidia](https://build.nvidia.com/models?q=nvidia)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
