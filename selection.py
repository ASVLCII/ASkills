"""Install intent-based selection independently of the legacy reply defaults."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parent
START = "<!-- askills:selection:start -->"
END = "<!-- askills:selection:end -->"


def install(home, remove=False, dry=False, isolated=False):
    def location(key, default):
        return default if isolated else Path(os.environ.get(key) or default)

    codex = location("CODEX_HOME", home / ".codex")
    hosts = {
        "codex": (codex, "AGENTS.md", "skills"),
        "claude": (location("CLAUDE_CONFIG_DIR", home / ".claude"), "CLAUDE.md", "skills"),
        "opencode": (location("XDG_CONFIG_HOME", home / ".config") / "opencode", "AGENTS.md", "skills"),
        "agy": (home / ".gemini", "AGENTS.md", "config/skills"),
    }
    template = (ROOT / "defaults/skill-selection.md").read_text(encoding="utf8").strip()
    style = (ROOT / "defaults/reply-style.md").read_text(encoding="utf8").strip()
    template = style + "\n\n" + template
    changes = {}
    journals = {}
    config = codex / "config.toml"
    plugins = {}
    if config.is_file() and not remove:
        with config.open("rb") as stream:
            plugins = tomllib.load(stream).get("plugins", {})
    for host, (base, filename, folder) in hosts.items():
        state = base / ".askills-selection.json"
        journal = base / ".askills-selection.pending.json"
        if not state.exists() and not journal.exists() and (remove or not (base.is_dir() if isolated else shutil.which(host))):
            continue
        old = json.loads(state.read_text(encoding="utf8")) if state.exists() else {}
        pending = json.loads(journal.read_text(encoding="utf8")) if journal.exists() else {}
        if not old:
            old = pending
        skills = base / folder
        files = {}
        native = []
        for skill in sorted((ROOT / "plugins").glob("*/skills/*/SKILL.md")):
            group = skill.parents[2].name
            if host == "codex" and plugins.get(group + "@as-local", {}).get("enabled") is True and any((base / "plugins/cache/as-local" / group).glob(
                    "*/skills/" + skill.parent.name + "/SKILL.md")):
                native.append(group)
                continue
            name = group + "-" + skill.parent.name
            for src in skill.parent.rglob("*"):
                if src.is_file() and "__pycache__" not in src.parts:
                    data = src.read_bytes()
                    if src == skill:
                        data = data.replace(b"name: " + skill.parent.name.encode(), b"name: " + name.encode(), 1)
                    files[skills / name / src.relative_to(skill.parent)] = data
        for source in (ROOT / "UTK/skills/utk", ROOT / "skills/anti-yap", ROOT / "skills/simple-dimple"):
            for src in source.rglob("*"):
                if src.is_file() and "__pycache__" not in src.parts:
                    files[skills / source.name / src.relative_to(source)] = src.read_bytes()
        if host == "opencode":
            files[base / "plugins/utk.js"] = (ROOT / "UTK/opencode/utk.mjs").read_bytes()
        if remove:
            files.clear()
        hashes = {}
        previous = old.get("files", {})
        planned = pending.get("files", {})
        interrupted = pending.get("before", {})
        current = {}
        for path in set(files) | {base / key for key in previous.keys() | planned.keys() | interrupted.keys()}:
            if not path.resolve().is_relative_to(base.resolve()) or path.is_symlink():
                raise ValueError(f"Unsafe destination {path}")
            key = path.relative_to(base).as_posix()
            if path.exists():
                current[key] = hashlib.sha256(path.read_bytes()).hexdigest()
            if key in current and current[key] not in (previous.get(key), planned.get(key), interrupted.get(key)):
                raise ValueError(f"Preserving unmanaged or edited file {path}")
            changes[path] = files.get(path)
            if path in files:
                hashes[key] = hashlib.sha256(files[path]).hexdigest()

        guide = base / filename
        original = guide.read_bytes() if guide.exists() else b""
        text = original.decode("utf8")
        if text.count(START) != text.count(END) or text.count(START) > 1 or text.find(START) > text.find(END):
            raise ValueError(f"Invalid markers in {guide}")
        if START in text:
            before, tail = text.split(START)
            after = tail.split(END)[1]
        else:
            before, after = text, ""
        discovery = f"Look for group-skill names such as ascode-debug under {skills}."
        if native:
            discovery = f"Use plugin:skill names such as ascode:debug in {codex}/plugins/cache/as-local/<plugin>/<version>/skills/<skill>. Find UTK and fallback skills in {skills}."
        newline = "\r\n" if "\r\n" in text else "\n"
        block = newline.join([START, *template.format(discovery=discovery).splitlines(), END])
        separator = old.get("separator", newline * 2 if before else "")
        if START not in text and not remove:
            before += separator
        if remove and START in text:
            before = before.removesuffix(separator)
        result = (before + ("" if remove else block) + after).encode()
        created = old.get("created", not guide.exists())
        changes[guide] = None if remove and created and not result else result
        record = dict(files=hashes, created=created, separator=separator)
        changes[state] = None if remove else json.dumps(record, sort_keys=True).encode()
        # Record both sides before replacing files. A retry accepts only known bytes.
        if current != hashes or journal.exists():
            journals[journal] = json.dumps(dict(record, before=current), sort_keys=True).encode()
            changes[journal] = None
        print(host, guide, len(files), "managed files")
    count = 0
    for path, data in [*journals.items(), *changes.items()]:
        if (path.read_bytes() if path.exists() else None) == data:
            continue
        count += 1
        if dry:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.name in ("AGENTS.md", "CLAUDE.md"):
            with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.name+".", suffix=".bak", delete=False) as backup:
                backup.write(path.read_bytes())
        if data is None:
            path.unlink()
        else:
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
                temp.write(data)
            try:
                os.replace(temp.name, path)
            finally:
                Path(temp.name).unlink(missing_ok=True)
    print(count, "file changes")
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--home", type=Path, default=os.getenv("ASKILLS_HOME"))
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--uninstall", action="store_true")
    args = parser.parse_args()
    install(args.home or Path.home(), args.uninstall, args.dry_run, args.home is not None)
