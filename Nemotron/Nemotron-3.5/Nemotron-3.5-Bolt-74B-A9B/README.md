# Nemotron 3.5 Bolt 74B-A9B

**Generation:** Nemotron-3.5  
**Role:** Open local-oriented agent model optimized for everyday tasks on NVIDIA RTX and DGX Spark systems.  
**Primary focus:** Local coding assistants, desktop development tasks, tool-assisted maintenance, and privacy-conscious workflows.  
**Access:** Released for local NVIDIA RTX/DGX Spark deployment; practical availability depends on hardware, memory, and runtime.  
**Status:** Editorially reviewed; not benchmark-tested. Checked 6 December 2026.

## Model-specific operating method

A local-first 74B-A9B model intended for NVIDIA RTX/DGX Spark workflows; deployment fit must be checked against the actual device.

Treat local inference as a hardware-constrained deployment. Inspect runtime compatibility, quantization, available memory, context configuration, and tool integration before recommending a workload. Avoid assuming that a 24GB deployment configuration fits every GPU or that all local runtimes expose the same tool-calling behavior. Keep edits incremental and verify with the repository's own toolchain.

## Files

- [SYSTEM.md](./SYSTEM.md) — persistent instruction.
- [PROMPTS.md](./PROMPTS.md) — three independent, target-specific task workflows.
- [README.md](./README.md) — model identity, access notes, and usage guidance.

## Direct raw links

- [Raw SYSTEM.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Bolt-74B-A9B/SYSTEM.md)
- [Raw PROMPTS.md](https://raw.githubusercontent.com/ZeeinJordansky/VibeAI/main/Nemotron/Nemotron-3.5/Nemotron-3.5-Bolt-74B-A9B/PROMPTS.md)

## Official source

[https://research.nvidia.com/labs/nemotron/projects/](https://research.nvidia.com/labs/nemotron/projects/)

Availability, naming, model snapshots, tool calling, and context limits can vary between first-party applications, APIs, cloud marketplaces, and local serving runtimes. Confirm the exact model selected in the active interface before relying on model-specific features.
