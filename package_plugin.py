"""Build a local marketplace without copying private workspace files."""
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
manifest = json.loads((root / ".codex-plugin/plugin.json").read_text())
prefix = "plugins/askills/"
source = "./plugins/askills"
entry = {"name": "askills", "source": {"source": "local", "path": source},
         "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}}
market = {"name": "askills-local", "plugins": [entry]}
claude = {k: v for k, v in manifest.items() if k != "skills"}
with ZipFile(root / "ASkills-plugin.zip", "w", ZIP_DEFLATED) as out:
    out.writestr(".agents/plugins/marketplace.json", json.dumps(market, indent=2))
    out.writestr(".claude-plugin/marketplace.json", json.dumps({
        "name": market["name"], "owner": manifest["author"],
        "plugins": [{"name": "askills", "source": source, "description": manifest["description"]}]
    }, indent=2))
    out.writestr(prefix + ".claude-plugin/plugin.json", json.dumps(claude, indent=2))
    for name in [".codex-plugin/plugin.json", "LICENSE", "defaults/reply-style.md"]:
        out.write(root / name, prefix + name)
    for skill in "askills anti-yap simple-dimple resume reconcile takeover council review-loop".split():
        for file in ["SKILL.md", "agents/openai.yaml"]:
            path = root / "skills" / skill / file
            if file == "SKILL.md" or path.exists():
                out.write(path, prefix + path.relative_to(root).as_posix())
    out.write(root / "skills/askills/SKILL.md", "GUIDE.md")
    out.write(root / "PLUGIN.md", "README.md")
