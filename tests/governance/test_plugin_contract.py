"""Repo-level contract: the skill is a standalone, dependency-free artifact."""

import tomllib
from pathlib import Path


def test_runtime_has_no_external_dependencies() -> None:
    root = Path(__file__).resolve().parents[2]
    manifest = root / "pkgs/070-facade/huh/pyproject.toml"
    project = tomllib.loads(manifest.read_text(encoding="utf-8"))["project"]
    assert project.get("dependencies", []) == []
    assert project["name"] == "huh"
