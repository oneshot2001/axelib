"""Tests for YAML manifest loader."""

import pytest

from axelib.manifest.loader import ManifestError, load_yaml


def test_load_valid_yaml(tmp_path: pytest.TempPathFactory) -> None:
    f = tmp_path / "test.yaml"  # type: ignore[operator]
    f.write_text("apiVersion: tapctl/v1\nkind: MetadataStream\nmetadata:\n  name: test\n")
    result = load_yaml(f, strict_env=False)
    assert result["apiVersion"] == "tapctl/v1"
    assert result["metadata"]["name"] == "test"


def test_load_missing_file() -> None:
    with pytest.raises(ManifestError, match="not found"):
        load_yaml("/nonexistent/path.yaml")


def test_load_invalid_yaml(tmp_path: pytest.TempPathFactory) -> None:
    f = tmp_path / "bad.yaml"  # type: ignore[operator]
    f.write_text(":\n  - [\ninvalid")
    with pytest.raises(ManifestError, match="Invalid YAML"):
        load_yaml(f, strict_env=False)


def test_load_non_mapping(tmp_path: pytest.TempPathFactory) -> None:
    f = tmp_path / "list.yaml"  # type: ignore[operator]
    f.write_text("- item1\n- item2\n")
    with pytest.raises(ManifestError, match="YAML mapping"):
        load_yaml(f, strict_env=False)


def test_env_interpolation(
    tmp_path: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("TEST_PASS", "secret123")
    f = tmp_path / "env.yaml"  # type: ignore[operator]
    f.write_text("password: ${TEST_PASS}\n")
    result = load_yaml(f, strict_env=True)
    assert result["password"] == "secret123"
