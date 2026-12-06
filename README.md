# VibeAI

<p align="center">
  <strong>A curated collection of practical prompts and instructions for AI tools.</strong>
  <br />
  <sub>Clear instructions. Better workflows. More useful results.</sub>
</p>

<p align="center">
  <a href="https://github.com/ZeeinJordansky/VibeAI">Repository</a>
  ·
  <a href="https://github.com/ZeeinJordansky/VibeAI/issues">Issues</a>
  ·
  <a href="LICENSE">MIT License</a>
</p>

---

## About

**VibeAI** is an organized library of prompts, system instructions, and reusable workflows designed to help people get more consistent results from artificial intelligence.

The collection is organized **by AI platform and model**. Each platform has its own dedicated space, so instructions can be written for the way that particular AI works instead of forcing every model into one generic prompt.

The goal is quality over quantity: useful, understandable, maintainable instructions that can be copied and adapted without unnecessary cleanup.

## AI platforms

Prompts for each AI are maintained separately. A platform's directory may contain:

- **System instructions** — persistent behavior, role, and response rules.
- **Task prompts** — focused instructions for specific jobs.
- **Workflows** — multi-step processes for repeatable tasks.
- **Templates** — reusable prompts with clearly marked variables.
- **Examples** — practical input and expected-output examples, where useful.

### Available collections

- [Google Gemini](Gemini/README.md) — model-specific instructions, including Gemini 3 and Gemini 4.

New platform collections are added as they are prepared.

## Repository organization

The repository follows a platform-first structure:

```text
VibeAI/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── Gemini/
│   ├── README.md
│   ├── MODELS.md
│   └── Gemini-4/
│       ├── Argon/
│       ├── Carbon/
│       ├── Neon/
│       ├── Hydrogen/
│       ├── Live/
│       └── Live-Translate/
└── <platform>/
```

Each platform directory documents its own contents, compatibility notes, and usage guidance. The exact structure can evolve as the collection grows.

## How to use

1. Open the directory for the AI platform you use.
2. Browse its categories and choose an instruction that matches your task.
3. Read the usage notes and replace any clearly marked variables.
4. Copy the prompt into the appropriate chat, system-instructions, or project-instructions field.
5. Adapt it to your context when needed.

Unless a prompt says otherwise, treat examples and placeholders as guidance rather than literal input.

## Quality principles

Every contribution should aim to be:

- **Purposeful** — solve a clear problem or improve a real workflow.
- **Specific** — state the role, task, constraints, and expected output where relevant.
- **Model-aware** — live in the directory for the AI it was written for.
- **Reusable** — identify variables and avoid unnecessary personal assumptions.
- **Honest** — never claim a prompt was tested on a model or version unless it actually was.
- **Maintainable** — use clear names, concise documentation, and avoid duplicates.

## Contributing

Contributions are welcome. Before adding a prompt:

1. Check the relevant platform directory for an existing equivalent.
2. Use a descriptive filename and follow the platform's existing structure.
3. Include a short explanation of the prompt's purpose and any required variables.
4. Mention model/version compatibility only when known.
5. Remove secrets, private data, and unrelated personal information.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution format and review criteria.

## License

VibeAI is distributed under the [MIT License](LICENSE).

Unless a file or directory states otherwise, contributions made to this repository are provided under the same license.

---

<p align="center">
  <sub>Built to make working with AI more deliberate, effective, and repeatable.</sub>
</p>
