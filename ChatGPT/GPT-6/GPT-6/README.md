# GPT-6 — Chat experience

**Platform:** ChatGPT Chat  
**Instruction version:** 2.1.0  
**Focus:** General ChatGPT assistance with product-aware model routing and implementation-first software engineering.

## Files
- [SYSTEM.md](./SYSTEM.md) — persistent instruction for the regular ChatGPT experience.
- [PROMPTS.md](./PROMPTS.md) — 18 task workflows, including implementation, debugging, architecture, and research.

## Model mapping

The GPT-6 selector in regular Chat is a product experience, not a guarantee of one fixed backend in every plan or reasoning level. OpenAI's current documentation says GPT-6 Sol powers the standard Instant through Extra High levels, while GPT-6 Pro is powered by GPT-6 Astra. Free/Go availability may use GPT-5.6 Luna. See the [official ChatGPT model guide](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt).

For model-specific instructions, use the corresponding Sol or Astra folder in this family. Reasoning effort levels are settings, not separate model directories.

## Engineering expectation

For code requests, use available repository tools to inspect and modify the project. Build a correct implementation across affected layers, add regression coverage, run available checks, and review the result. Do not merely recite programming rules or offer generic recommendations.

## Validation

Editorially reviewed; not benchmark-tested. A model selection or instruction file does not grant tools, permissions, or guaranteed URL retrieval.
