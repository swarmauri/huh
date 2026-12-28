"""Contract tests for the installed Huh package and portable plugin."""

import json
from importlib.metadata import version
from pathlib import Path

import pytest
from huh import export_plugin, skill_text


def test_skill_instructions() -> None:
    skill = skill_text()
    assert skill.startswith("---\nname: huh\n")
    assert '"huh?"' in skill
    assert "why" in skill and "how" in skill
    assert "concrete example" in skill
    assert "do not expose private reasoning" in skill.lower()


def test_export_is_portable_and_versioned(tmp_path: Path) -> None:
    dest = export_plugin(tmp_path / "plugin")
    assert (dest / "skills/huh/SKILL.md").read_text(encoding="utf-8") == skill_text()
    for filename in ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json"):
        manifest = json.loads((dest / filename).read_text(encoding="utf-8"))
        assert manifest["name"] == "huh"
        assert manifest["version"] == version("huh")
    assert not (dest / "mcp.json").exists()


def test_export_does_not_overwrite(tmp_path: Path) -> None:
    existing = tmp_path / "existing"
    existing.mkdir()
    sentinel = existing / "keep.txt"
    sentinel.write_text("keep", encoding="utf-8")
    with pytest.raises(FileExistsError):
        export_plugin(existing)
    assert sentinel.read_text(encoding="utf-8") == "keep"
    assert list(existing.iterdir()) == [sentinel]
