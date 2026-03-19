"""Tests for environment variable interpolation."""

import os

import pytest

from axelib.manifest.interpolate import InterpolationError, interpolate_env_vars


def test_basic_interpolation(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MY_VAR", "hello")
    assert interpolate_env_vars("value: ${MY_VAR}") == "value: hello"


def test_multiple_vars(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("HOST", "broker.local")
    monkeypatch.setenv("PORT", "1883")
    result = interpolate_env_vars("${HOST}:${PORT}")
    assert result == "broker.local:1883"


def test_missing_var_strict() -> None:
    # Ensure the var is not set
    os.environ.pop("NONEXISTENT_VAR_12345", None)
    with pytest.raises(InterpolationError, match="NONEXISTENT_VAR_12345"):
        interpolate_env_vars("${NONEXISTENT_VAR_12345}", strict=True)


def test_missing_var_lenient() -> None:
    os.environ.pop("NONEXISTENT_VAR_12345", None)
    result = interpolate_env_vars("${NONEXISTENT_VAR_12345}", strict=False)
    assert result == ""


def test_no_vars() -> None:
    text = "no variables here"
    assert interpolate_env_vars(text) == text


def test_partial_match(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("REAL", "yes")
    result = interpolate_env_vars("$NOT_A_VAR but ${REAL}")
    assert result == "$NOT_A_VAR but yes"
