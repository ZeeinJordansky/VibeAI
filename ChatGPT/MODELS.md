# ChatGPT model catalog

**Catalog updated:** 2026-12-06  
**Organization:** platform → model generation/family → exact model or named Chat experience.

| Family | Model / experience | Surface and intended role | Persistent instruction | Task prompts |
|---|---|---|---|---|
| GPT-6 | GPT-6 | Regular Chat experience; standard levels use GPT-6 Sol, Pro uses GPT-6 Astra | [SYSTEM](./GPT-6/GPT-6/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6/PROMPTS.md) |
| GPT-6 | GPT-6 Sol | Regular Chat runtime for Instant–Extra High; Work/Codex availability varies | [SYSTEM](./GPT-6/GPT-6-Sol/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6-Sol/PROMPTS.md) |
| GPT-6 | GPT-6 Astra | Chat Pro runtime; also Work/Codex where available | [SYSTEM](./GPT-6/GPT-6-Astra/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6-Astra/PROMPTS.md) |
| GPT-6 | GPT-6.2 Astra | Work/Codex and API; complex coding and professional work | [SYSTEM](./GPT-6/GPT-6.2-Astra/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6.2-Astra/PROMPTS.md) |
| GPT-6 | GPT-6.2 Sol | Work/Codex and API; balanced multi-step tasks | [SYSTEM](./GPT-6/GPT-6.2-Sol/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6.2-Sol/PROMPTS.md) |
| GPT-6 | GPT-6.1 Sol | Work/Codex; long-context professional tasks | [SYSTEM](./GPT-6/GPT-6.1-Sol/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6.1-Sol/PROMPTS.md) |
| GPT-6 | GPT-6.1 Terra | Work/Codex where account/workspace exposes it | [SYSTEM](./GPT-6/GPT-6.1-Terra/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6.1-Terra/PROMPTS.md) |
| GPT-6 | GPT-6 Luna | Work/Codex fast focused option; access varies | [SYSTEM](./GPT-6/GPT-6-Luna/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6-Luna/PROMPTS.md) |
| GPT-6 | GPT-6 Rosalind Research | Restricted Work/Codex/API research; not regular Chat | [SYSTEM](./GPT-6/GPT-6-Rosalind-Research/SYSTEM.md) | [PROMPTS](./GPT-6/GPT-6-Rosalind-Research/PROMPTS.md) |
| GPT-5.6 | GPT-5.6 Sol | Legacy Chat and Work/Codex; planned retirement 2026-12-23 | [SYSTEM](./GPT-5.6/GPT-5.6-Sol/SYSTEM.md) | [PROMPTS](./GPT-5.6/GPT-5.6-Sol/PROMPTS.md) |
| GPT-5.6 | GPT-5.6 Sol Pro | Legacy Pro option for demanding tasks | [SYSTEM](./GPT-5.6/GPT-5.6-Sol-Pro/SYSTEM.md) | [PROMPTS](./GPT-5.6/GPT-5.6-Sol-Pro/PROMPTS.md) |
| GPT-5.6 | GPT-5.6 Terra | Legacy Work/Codex; planned retirement 2026-12-23 | [SYSTEM](./GPT-5.6/GPT-5.6-Terra/SYSTEM.md) | [PROMPTS](./GPT-5.6/GPT-5.6-Terra/PROMPTS.md) |
| GPT-5.6 | GPT-5.6 Luna | Fast default for eligible Free/Go; Work/Codex where available | [SYSTEM](./GPT-5.6/GPT-5.6-Luna/SYSTEM.md) | [PROMPTS](./GPT-5.6/GPT-5.6-Luna/PROMPTS.md) |

## Important product distinctions

- In regular Chat, GPT-6 is a product selection. OpenAI documents GPT-6 Sol as the runtime for Instant through Extra High, and GPT-6 Pro as powered by GPT-6 Astra. GPT-6 Pro is not a separate GPT-6.2 Pro model.
- GPT-6.2 Astra and GPT-6.2 Sol are selectable in ChatGPT Work and Codex, and are also API models. They do not replace the regular Chat model picker.
- GPT-6.1 Sol and GPT-6.1 Terra, GPT-6 Luna, and GPT-6 Rosalind Research have surface- and account-specific availability. Rosalind Research is restricted and is not selectable in regular Chat.
- GPT-6.1 Sol has a documented 500,000-token default context window in Work and Codex.
- OpenAI announced planned retirement of GPT-5.6 Sol and GPT-5.6 Terra from Chat and Work/Codex on 2026-12-23. GPT-5.6 Luna remains available in Work/Codex; GPT-5.6 Sol Pro remains the GPT-5.6 Pro option.

## Official references

- [GPT-6 and other models in ChatGPT](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt)
- [ChatGPT Work and Codex model availability](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
- [GPT-6 Astra usage and model comparison](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex)
- [Model release notes](https://help.openai.com/ru-ru/articles/9624314-model-release-notes)

Availability can change by plan, account, region, workspace policy, rollout, and product surface. This catalog describes VibeAI instruction targets; it is not a guarantee that every listed model appears in every account's picker.
