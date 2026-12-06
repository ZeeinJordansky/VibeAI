# ChatGPT — VibeAI instruction library

Model-specific operating instructions and task workflows for ChatGPT.

## Model catalog

| Family | Model | Persistent instruction | Task prompts |
|---|---|---|---|
| GPT-6 | GPT-6 | [SYSTEM.md](GPT-6/GPT-6/SYSTEM.md) | [PROMPTS.md](GPT-6/GPT-6/PROMPTS.md) |

## Folder structure

```text
ChatGPT/
└── GPT-6/
    ├── README.md
    └── GPT-6/
        ├── README.md
        ├── SYSTEM.md
        └── PROMPTS.md
```

This follows the same platform → generation/family → model structure as the Gemini collection.

## Which file should I use?

- **SYSTEM.md** defines persistent operating behavior across task types.
- **PROMPTS.md** contains complete task-specific workflows. Select one prompt; do not stack unrelated scenarios.
- **README.md** explains the model's intended focus and how to apply the files.

## Applying instructions

Use SYSTEM.md in a supported persistent instruction field, such as a project or custom-instruction surface. For an individual task, use the relevant prompt from PROMPTS.md. A raw URL is a reference, not an instruction installation mechanism. If ChatGPT cannot read the linked file, copy its contents into the supported field or current conversation.

Instructions cannot grant browsing, code execution, memory, file access, connected apps, account permissions, or external-action authority. Use only tools available and authorized in the current interface. Verify tool results before claiming completion.

## Validation

The collection is editorially reviewed for clarity, model fit, evidence integrity, failure handling, and maintainability. It is not benchmark-tested. See the [project quality standard](../QUALITY.md).
