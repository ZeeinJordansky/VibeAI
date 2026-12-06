# ChatGPT — VibeAI

A model-specific library of persistent operating instructions and ready-to-use task workflows for ChatGPT.

## Start here

- [Choose the model and open raw instruction links](START-HERE.md)
- [ChatGPT model catalog](MODELS.md)
- [Quality guidance](QUALITY.md)
- [Collection changelog](CHANGELOG.md)

## Directory layout

The collection follows the same platform → generation/family → exact model hierarchy as the Gemini collection. Each concrete model owns its SYSTEM.md, PROMPTS.md, and README.md.

## Current coverage

- **GPT-6:** persistent instruction for general reasoning, tool-assisted research, engineering, writing, data analysis, and long-running project work.
- **15 task prompts:** independent workflows for production engineering, research, auditing, debugging, architecture, data, UX, security, incidents, integrations, and migrations.

## Compatibility and status

Instructions do not install themselves, modify model weights, or grant unavailable capabilities. Use them only through ChatGPT surfaces that support persistent instructions or by including the content in the current conversation.

Version 2.0.0 is editorially reviewed and not benchmark-tested. No measured performance gain is claimed without reproducible comparisons.
