"""Exercise the plugin export through the public command entry point."""

import subprocess
import sys
from pathlib import Path


def test_cli_exports_skill_to_new_directory(tmp_path: Path) -> None:
    target = tmp_path / "huh"
    result = subprocess.run(
        [sys.executable, "-m", "huh", "export", str(target)],
        capture_output=True,
        text=True,
        check=False,
        timeout=10,
    )
    assert result.returncode == 0, result.stderr
    assert (target / "skills/huh/SKILL.md").is_file()
    assert (target / ".codex-plugin/plugin.json").is_file()
    assert (target / ".claude-plugin/plugin.json").is_file()
