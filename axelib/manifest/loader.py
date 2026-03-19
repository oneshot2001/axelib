"""Generic YAML manifest loader with env var interpolation."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from axelib.manifest.interpolate import interpolate_env_vars


class ManifestError(Exception):
    """Human-readable manifest parsing error."""


def load_yaml(path: str | Path, strict_env: bool = True) -> dict[str, Any]:
    """Load a YAML manifest with environment variable interpolation.

    Returns a raw dict — tool-specific Pydantic validation is the caller's responsibility.

    Args:
        path: Path to the YAML manifest file.
        strict_env: If True, fail on undefined env vars.

    Returns:
        Parsed YAML as a dict.

    Raises:
        ManifestError: On file read, YAML parse, or interpolation failure.
    """
    path = Path(path)

    if not path.exists():
        raise ManifestError(f"Manifest file not found: {path}")

    try:
        raw = path.read_text()
    except OSError as e:
        raise ManifestError(f"Cannot read manifest: {e}") from e

    try:
        interpolated = interpolate_env_vars(raw, strict=strict_env)
    except Exception as e:
        raise ManifestError(f"Environment variable error: {e}") from e

    try:
        data = yaml.safe_load(interpolated)
    except yaml.YAMLError as e:
        raise ManifestError(f"Invalid YAML: {e}") from e

    if not isinstance(data, dict):
        raise ManifestError("Manifest must be a YAML mapping (not a list or scalar)")

    return data
