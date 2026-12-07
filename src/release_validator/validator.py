"""Validation rules for a small, GitHub-style release metadata document."""

from __future__ import annotations

import re
from typing import Any

_SEMVER_TAG = re.compile(
    r"^v"
    r"(0|[1-9]\d*)\."
    r"(0|[1-9]\d*)\."
    r"(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)


def validate_release_metadata(metadata: Any) -> list[str]:
    """Return validation issues for a GitHub release metadata object.

    The document requires a v-prefixed semantic-version ``tag_name`` and a
    non-empty ``name``. ``body``, ``draft``, and ``prerelease`` are optional,
    but must have the appropriate type when supplied.
    """
    if not isinstance(metadata, dict):
        return ["metadata must be a JSON object"]

    issues: list[str] = []
    tag_name = metadata.get("tag_name")
    if not isinstance(tag_name, str) or not _SEMVER_TAG.fullmatch(tag_name):
        issues.append(
            "tag_name must be a v-prefixed semantic version (for example, v1.2.3)"
        )

    name = metadata.get("name")
    if not isinstance(name, str) or not name.strip():
        issues.append("name must be a non-empty string")

    if "body" in metadata and not isinstance(metadata["body"], str):
        issues.append("body must be a string when provided")

    for flag in ("draft", "prerelease"):
        if flag in metadata and not isinstance(metadata[flag], bool):
            issues.append(f"{flag} must be a boolean when provided")

    return issues
