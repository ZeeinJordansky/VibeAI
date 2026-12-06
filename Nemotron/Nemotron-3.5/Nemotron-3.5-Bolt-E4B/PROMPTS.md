# Nemotron 3.5 Bolt E4B — Task prompt library

> **Version:** 2.2.0
> **Target:** Nemotron 3.5 Bolt E4B  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Explain a code path accurately

Inspect the supplied code and trace the relevant function calls and data flow. Explain what happens in execution order, identify assumptions and error handling, and cite exact file/function locations. Do not extrapolate beyond the visible code.

## 2. Make a tiny isolated correction

Inspect the exact file and nearby caller/test. Implement only the stated correction, add a concise regression test if the environment supports it, and run the focused test. If the change crosses multiple architectural boundaries, stop and describe the missing context instead of guessing.

## 3. Classify code issues for escalation

Review each supplied issue and label it as simple/isolated, cross-module, security-sensitive, or insufficiently specified. Preserve IDs and supporting evidence. Recommend which items can safely be handled locally and which require deeper repository analysis.


## 4. Small-runtime bounded code patch

Implement one clearly specified bug fix in a constrained local runtime. Inspect the nearest source, callers, tests and relevant project instructions. State one observable acceptance criterion, make the smallest complete change and add a focused regression. Use the narrowest available test and build checks; report resource or context limitations that prevented broader verification. Stop rather than guessing when a missing dependency or tool blocks a safe change.

