"""Access and export the portable Huh coding-agent skill."""

from importlib.resources import files
from pathlib import Path

__all__ = ["export_plugin", "skill_text"]

_PLUGIN_FILES = (
    "plugin.json",
    ".codex-plugin/plugin.json",
    ".claude-plugin/plugin.json",
    "skills/huh/SKILL.md",
)


def skill_text() -> str:
    """Return the canonical skill instructions from the installed package."""
    return files("huh").joinpath("plugin", "skills", "huh", "SKILL.md").read_text(
        encoding="utf-8"
    )


def export_plugin(destination: Path) -> Path:
    """Export the complete plugin to a new directory; never overwrite files."""
    destination.mkdir(parents=True, exist_ok=False)
    source = files("huh").joinpath("plugin")
    for relative in _PLUGIN_FILES:
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.joinpath(*relative.split("/")).read_bytes())
    return destination
