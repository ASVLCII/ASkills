import tempfile
from pathlib import Path
from selection import install, START

with tempfile.TemporaryDirectory() as directory:
    home = Path(directory)
    for base in [".codex", ".claude", ".config/opencode", ".gemini"]:
        (home/base).mkdir(parents=True)
    guide = home/".codex/AGENTS.md"
    original = b"existing\r\n"
    guide.write_bytes(original)
    assert install(home, dry=True, isolated=True)
    assert guide.read_bytes() == original
    assert install(home, isolated=True)
    assert install(home, isolated=True) == 0
    assert guide.read_text().count(START) == 1
    skills = home/".claude/skills"
    assert len(list(skills.glob("*/SKILL.md"))) == 33
    for name in ("anti-yap", "simple-dimple"):
        assert (skills/name/"SKILL.md").is_file()
        assert name in guide.read_text()
    for path in skills.glob("*/SKILL.md"):
        assert path.read_text(encoding="utf8").splitlines()[1] == "name: " + path.parent.name
    file = skills/"ascode-debug/SKILL.md"
    prior = file.read_bytes()
    file.write_bytes(b"edited")
    try:
        install(home, remove=True, isolated=True)
    except ValueError:
        assert file.read_bytes() == b"edited"
    else:
        raise AssertionError("overwrote local edits")
    file.write_bytes(prior)
    install(home, remove=True, isolated=True)
    assert guide.read_bytes() == original
    assert not list(skills.glob("*/SKILL.md"))
    assert not (home/".claude/CLAUDE.md").exists()
