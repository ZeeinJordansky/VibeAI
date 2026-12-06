# Contributing to VibeAI

Thank you for helping improve VibeAI.

The repository keeps instructions for each AI platform separate. Please add a contribution to the platform it was written for rather than placing model-specific instructions in a shared, generic folder.

## Before submitting

- Search the repository for similar prompts to avoid duplicates.
- Confirm that the prompt has a clear purpose and a practical use case.
- Do not include API keys, passwords, private conversations, personal data, or other secrets.
- Do not describe a prompt as tested unless you have actually tested it.

## Recommended prompt format

Use this structure when it fits the contribution:

```markdown
# Prompt title

A short explanation of what this prompt is intended to do.

## Compatibility

- AI platform:
- Model or version: (if known)
- Last tested: (if tested)

## Prompt

Paste the complete, ready-to-use prompt here.

## Variables

- `[VARIABLE]` — explain what the user should replace.

## Usage notes

Explain any setup requirements, limitations, or useful context.
```

Not every prompt needs every section. Keep the document focused and omit fields that do not apply.

## Writing guidelines

1. Use a descriptive, lowercase filename, for example `code-review.md`.
2. Keep one primary purpose per prompt.
3. Make requirements and expected output explicit.
4. Mark replaceable values clearly, using `[UPPERCASE_VARIABLE]`.
5. Prefer concrete constraints over vague requests such as "make it perfect".
6. Keep prompts readable and remove repetition that does not improve the result.
7. Add examples only when they clarify how to use the prompt.
8. Preserve the language the prompt is designed for; explain language-specific behavior where necessary.

## Review checklist

Before submitting, check that:

- [ ] The prompt belongs to the correct AI platform.
- [ ] Its purpose is clear.
- [ ] Variables and setup steps are explained.
- [ ] It contains no secrets or private information.
- [ ] It does not duplicate an existing contribution.
- [ ] Compatibility and testing claims are accurate.

By contributing, you agree that your contribution will be distributed under the repository's [MIT License](LICENSE), unless you clearly state otherwise and the maintainers accept that exception.
