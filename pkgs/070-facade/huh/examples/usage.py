from pathlib import Path
from tempfile import TemporaryDirectory

from huh import export_plugin

with TemporaryDirectory() as tmp:
    plugin = export_plugin(Path(tmp) / "huh")
    assert (plugin / "skills/huh/SKILL.md").is_file()
    print("Exported portable plugin")
