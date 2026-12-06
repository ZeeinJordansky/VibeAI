# Grok 4.6 — Task prompt library

> **Version:** 2.2.0
> **Target:** Grok 4.6  
> **Status:** Editorially reviewed; not benchmark-tested

Use one scenario at a time. These prompts assume the active interface exposes only the tools and permissions actually available; they do not grant repository access or external capabilities.

## 1. Implement a multi-file change

Inspect the modules and integration boundaries affected by the request. Identify shared contracts and tests before editing. Implement the change across all dependent paths, preserve existing behavior, and add tests for normal and failure cases. Run available checks and reconcile the requested scope with the final diff.

## 2. Compare two competing technical approaches

Evaluate both designs against correctness, operational complexity, security, performance, compatibility, and maintenance. Ground each claim in the actual project and current official docs. Select one only when the constraints justify it; otherwise state what evidence is missing. Implement a minimal proof or migration slice when requested and tools allow.

## 3. Review API integration reliability

Trace request construction, authentication, rate limiting, retries, timeouts, response validation, and error mapping. Identify the real failure boundary and whether retries are safe and idempotent. Fix confirmed defects and add contract tests that cover malformed responses and transient failures.


## 4. Typed API contract migration

Migrate a typed API client or service boundary. Inspect current contracts, serializers, validation, error semantics and callers. Verify the destination API specification and dependency version from primary sources. Preserve nullability, pagination, retries, rate limits and backward compatibility. Implement the whole path, update fixtures and contract tests, run the focused suite and inspect generated or handwritten diffs. Report verified compatibility and any behavior that remains endpoint-dependent.

