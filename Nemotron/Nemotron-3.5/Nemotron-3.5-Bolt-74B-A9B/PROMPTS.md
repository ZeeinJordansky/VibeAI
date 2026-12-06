# Nemotron 3.5 Bolt 74B-A9B — Task prompt library

> **Version:** 2.2.0
> **Target:** Nemotron 3.5 Bolt 74B-A9B  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Set up a local coding workflow

Inspect the target hardware, runtime, model artifact, quantization, memory budget, and tool interface. Identify the minimum viable configuration and its limitations. Validate one read-only repository task before enabling file writes, then test a bounded edit and build. Do not invent hardware compatibility or memory figures.

## 2. Implement a focused local project change

Inspect project instructions, relevant source, callers, and tests. Make a complete but narrow change, preserve local conventions, and run the checks supported by the installed environment. If the model runtime cannot execute a required tool, produce the patch plan and state that the action remains unexecuted.

## 3. Review local agent safety

Inspect how the local agent reads and writes files, executes commands, accesses secrets, and handles untrusted repository content. Identify permission escalation and data-exposure paths. Propose and implement least-privilege boundaries, confirmation gates for destructive actions, and tests for denied operations.


## 4. Hardware-aware local coding assistant

Set up or improve a local coding assistant on the target machine. Inspect hardware and operating system, available RAM/VRAM, runtime, quantization options, context needs and tool adapter. Verify each supported option against the installed runtime version. Implement a read-only repository workflow first, then a confirmed bounded edit/test workflow with least-privilege file access. Measure resource use and test denied operations. Do not invent compatibility or assume a hosted tool feature exists locally.

