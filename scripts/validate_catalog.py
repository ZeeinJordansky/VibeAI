#!/usr/bin/env python3
"""Validate VibeAI model folders, registry metadata and local Markdown links."""

from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "docs" / "MODEL-REGISTRY.json"
REQUIRED_PLATFORM_FILES = ("README.md", "START-HERE.md", "MODELS.md", "CHANGELOG.md", "MAINTENANCE.md")
REQUIRED_MODEL_FILES = ("README.md", "SYSTEM.md", "PROMPTS.md")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
PLACEHOLDER_RE = re.compile(r"\[(?:YOUR_|INSERT_|MODEL_ID|API_KEY|PLACEHOLDER)[^\]]*\]", re.I)


def main() -> int:
    errors: list[str] = []
    if not REGISTRY.is_file():
        print("ERROR: docs/MODEL-REGISTRY.json is missing")
        return 1
    try:
        registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot parse registry: {exc}")
        return 1

    entries = registry.get("models", [])
    if not isinstance(entries, list) or not entries:
        errors.append("Registry must contain a non-empty models array")
        entries = []

    today = date.today()
    registry_paths: list[str] = []
    valid_statuses = set(registry.get("review_policy", {}).get("status_values", []))
    for item in entries:
        if not isinstance(item, dict):
            errors.append("Registry contains a non-object model entry")
            continue
        required = ("platform", "family", "name", "path", "target_type", "status", "last_verified", "sources")
        missing = [key for key in required if not item.get(key)]
        if missing:
            errors.append(f"{item.get('name', '<unnamed>')}: missing {', '.join(missing)}")
            continue
        path = str(item["path"])
        registry_paths.append(path)
        if item["target_type"] not in ("model", "product_experience"):
            errors.append(f"{path}: invalid target_type {item['target_type']!r}")
        if item["status"] not in valid_statuses:
            errors.append(f"{path}: invalid lifecycle status {item['status']!r}")
        model_dir = ROOT / path
        if not model_dir.is_dir():
            errors.append(f"{path}: registry points to a missing directory")
            continue
        for filename in REQUIRED_MODEL_FILES:
            if not (model_dir / filename).is_file():
                errors.append(f"{path}: missing {filename}")
        if not isinstance(item["sources"], list) or not item["sources"]:
            errors.append(f"{path}: at least one official source URL is required")
        elif any(not isinstance(url, str) or not url.startswith("https://") for url in item["sources"]):
            errors.append(f"{path}: source entries must be HTTPS URLs")
        try:
            verified = date.fromisoformat(item["last_verified"])
            age = (today - verified).days
            threshold = int(item.get("review_interval_days", 30)) + 15
            if age > threshold:
                errors.append(f"{path}: source review is stale ({age} days; threshold {threshold})")
            if age < 0:
                errors.append(f"{path}: last_verified is in the future")
        except (ValueError, TypeError):
            errors.append(f"{path}: last_verified must be an ISO date")

    model_dirs = sorted({p.parent for p in ROOT.rglob("SYSTEM.md") if p.parent != ROOT})
    actual_paths = {p.relative_to(ROOT).as_posix() for p in model_dirs}
    listed_paths = set(registry_paths)
    for path in sorted(actual_paths - listed_paths):
        errors.append(f"{path}: model directory is not registered")
    for path in sorted(listed_paths - actual_paths):
        errors.append(f"{path}: registry path has no SYSTEM.md model directory")
    if len(registry_paths) != len(set(registry_paths)):
        errors.append("Registry contains duplicate model paths")

    platforms = sorted({path.split("/", 1)[0] for path in actual_paths})
    for platform in platforms:
        for filename in REQUIRED_PLATFORM_FILES:
            if not (ROOT / platform / filename).is_file():
                errors.append(f"{platform}: missing platform {filename}")

    checked_links = 0
    for markdown in ROOT.rglob("*.md"):
        if any(part in (".git", ".venv", "node_modules") for part in markdown.parts):
            continue
        try:
            content = markdown.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"{markdown.relative_to(ROOT)}: cannot read UTF-8 Markdown: {exc}")
            continue
        for match in LINK_RE.finditer(content):
            raw = match.group(1).strip().split()[0].strip("<>")
            if not raw or raw.startswith("#"):
                continue
            parsed = urlsplit(raw)
            if parsed.scheme or raw.startswith("//"):
                continue
            relative = unquote(parsed.path)
            if not relative:
                continue
            candidate = (markdown.parent / relative).resolve()
            checked_links += 1
            if candidate.is_dir():
                candidate = candidate / "README.md"
            if not candidate.exists():
                errors.append(f"{markdown.relative_to(ROOT)}: broken local link -> {raw}")

    for path in sorted(actual_paths):
        for filename in ("SYSTEM.md", "PROMPTS.md"):
            document = ROOT / path / filename
            if not document.is_file():
                continue
            content = document.read_text(encoding="utf-8")
            placeholder = PLACEHOLDER_RE.search(content)
            if placeholder:
                errors.append(f"{document.relative_to(ROOT)}: unresolved placeholder {placeholder.group(0)}")
            if not re.search(r"\*\*Validation(?: status)?:\*\*", content, re.I) and not re.search(r"\*\*Status:\*\*", content, re.I):
                errors.append(f"{document.relative_to(ROOT)}: validation/status metadata is missing")

    for item in registry.get("announced", []):
        if item.get("status") == "announced" and item.get("instruction_folder_created") is True:
            errors.append(f"{item.get('name')}: announced-only record must not claim a released-model folder")

    print(f"VibeAI catalog validation: {len(actual_paths)} model/product folders, {len(entries)} registry entries, {checked_links} local Markdown links.")
    if errors:
        print(f"FAILED: {len(errors)} issue(s)")
        for error in errors:
            print(f"- {error}")
        return 1
    print("OK: required files, registry, lifecycle dates, local links and instruction metadata are consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
