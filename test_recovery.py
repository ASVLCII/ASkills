from pathlib import Path
from unittest.mock import patch
from tempfile import TemporaryDirectory
import os
from selection import install

with TemporaryDirectory() as directory:
    home = Path(directory)
    base = home / ".codex"
    cached = base / "plugins/cache/as-local/ascode/1/skills/debug/SKILL.md"
    cached.parent.mkdir(parents=True)
    cached.write_text("cached")
    config = base / "config.toml"
    fallback = base / "skills/ascode-debug/SKILL.md"
    config.write_text('[plugins."ascode@as-local"]\nenabled = false')
    install(home, isolated=True)
    assert fallback.exists()
    config.write_text('[plugins."ascode@as-local"]\nenabled = true')
    install(home, isolated=True)
    assert not fallback.exists()
    install(home, remove=True, isolated=True)
    real = os.replace
    def interrupt(src, dst):
        if Path(dst).name == "AGENTS.md":
            raise OSError("simulated interruption")
        real(src, dst)
    try:
        with patch("os.replace", interrupt):
            install(home, isolated=True)
    except OSError as error:
        assert str(error) == "simulated interruption"
    else:
        raise AssertionError("did not interrupt")
    install(home, isolated=True)
    assert install(home, isolated=True) == 0
