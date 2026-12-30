# ASkills

Seven Markdown skills for clearer replies, reviews and handoffs. No required model, provider, OS, shell or Git host.

[AScode, ASresearch, ASdesign, ASwrite and ASK](COMPANIONS.md) are optional plugins with 30 specialist skills and five standalone alternatives.

[UTK — Ultimate Token Killer](UTK/README.md) is an optional companion for reducing agent context. It also has a [standalone repository](https://github.com/ASVLCII/UTK).

[Choose a skill](skills/askills/SKILL.md) · [Plugin setup](PLUGIN.md)

| Skill | Use it to |
| --- | --- |
| `simple-dimple` | Explain in plain words. |
| `anti-yap` | Cut filler and repetition. |
| `reconcile` | Decide whether to keep, update, rework, replace or retire old work. |
| `review-loop` | Review, fix and recheck within a round limit. |
| `resume` | Recover context and find the next step. |
| `council` | Weigh a decision from several perspectives without editing. |
| `takeover` | Finish work someone else started. |

## Install

The installer sets `simple-dimple` and `anti-yap` as reply defaults. Use `-NoInstructions`, `--no-instructions` or the [plugin](PLUGIN.md) to leave global instructions alone. Your explicit style and format requests always win.

Requires Git and either PowerShell (Windows) or Bash (macOS, Linux, WSL, Git Bash).

**Windows**

```powershell
git clone https://github.com/ASVLCII/ASkills.git
cd ASkills
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

**macOS / Linux**

```bash
git clone https://github.com/ASVLCII/ASkills.git
cd ASkills
chmod +x install.sh
./install.sh
```

Preview first with `.\install.ps1 -DryRun` or `./install.sh --dry-run`.

| PowerShell | Bash | Effect |
| --- | --- | --- |
| `-DryRun` | `--dry-run` | Show what would change without writing anything. |
| `-Uninstall` | `--uninstall` | Remove the installed skills and managed reply-style blocks. |
| `-NoSkills` | `--no-skills` | Skip installing the skills. |
| `-NoInstructions` | `--no-instructions` | Skip installing the default reply style. |

Rerunning the installer updates only its `askills:default` block in instruction files. Delete that block to remove the defaults while keeping the skills.

## Install locations

### Skills

Copied from `skills/` into global skill folders:

| Location | Read by |
| --- | --- |
| `~/.agents/skills/` | Codex, OpenCode, GitHub Copilot, Pi, Kiro, Cursor / Grok Build, fx, and other Agent Skills compatible tools |
| `~/.claude/skills/` | Claude Code (also an OpenCode compatibility path) |
| `~/.kiro/skills/` | Kiro versions before 3.7.1 |
| `~/.gemini/config/skills/` | Antigravity |

If `CLAUDE_CONFIG_DIR` is set, the installer uses `$CLAUDE_CONFIG_DIR` instead of `~/.claude`.

### Default reply style

The installer adds [reply defaults](defaults/reply-style.md) to these files inside an `askills:default` block.

| File | Provider |
| --- | --- |
| `~/.codex/AGENTS.md` | Codex |
| `~/.claude/CLAUDE.md` | Claude Code |
| `~/.config/opencode/AGENTS.md` | OpenCode |
| `~/.copilot/copilot-instructions.md` | GitHub Copilot CLI |
| `~/.pi/agent/AGENTS.md` | Pi |
| `~/.kiro/steering/AGENTS.md` | Kiro |
| `~/.fx/AGENTS.md` | fx |
| `~/.gemini/AGENTS.md` | Antigravity |
| `~/.cursor/rules/askills.mdc` | Cursor / Cursor SDK rule files |

## Use them in T3 Code

1. Run the installer on the machine that runs the T3 Code server.
2. In T3 Code, run **Restart agent session** from the command palette, or start a new thread.
3. Type `$` (or `/`) in the composer to see the installed skills.

Skills are enabled by default. T3 Code has no shared global instructions across providers. The installer writes to each provider's file listed above.

For **Muse Code** (no `$` menu) and **third-party ACP agents** (agent-provided skills), paste [the reply defaults](defaults/reply-style.md) into the provider's global instructions. If Cursor or Grok Build ignores home rules, use User Rules.

## Manual install

Copy the folders under `skills/` to `~/.agents/skills/` globally or `.agents/skills/` in one project. For Claude Code, use `~/.claude/skills/` or `.claude/skills/`. Other hosts can point to the same folders.

Each `SKILL.md` declares a name and description. Optional `agents/openai.yaml` files supply Codex labels.

## Using the skills

- `$council Should we rewrite the API?`
- `$reconcile Is this migration plan still right?`
- `$council $simple-dimple Should I switch to Linux?`

Keep warnings, uncertainty and facts that affect the decision, even in short replies. A review or catch-up request never authorizes publishing, closing or force-pushing. Skills distinguish blocked, skipped, failed and passed checks. Claiming a problem could not be reproduced requires an actual attempt.

## Build and test

With Python 3.9+, run `python package_plugin.py` to build `ASkills-plugin.zip`. It includes a local marketplace, seven skills, the selection guide and optional reply defaults.

Run the [64 stress tests](tests/README.md) against any model to check replies, handoffs, decisions and combined requests.

## Credits and license

Inspired by [TStack](https://github.com/t3dotgg/tstack). Released under the [MIT License](LICENSE).

## Automatic skill selection

Run `./install.ps1 -Selection -DryRun` on Windows or `bash install.sh --selection --dry-run` on Unix. Remove the dry-run option to apply. Requires Python 3.11+. Repeat to update. Add `-Uninstall` or `--uninstall` to remove managed files and instructions.

This separate mode detects codex, claude, opencode and agy on PATH. It leaves the legacy reply defaults alone. It applies Anti-Yap and Simple Dimple to every reply and installs 30 namespaced skills and UTK, reusing enabled native Codex groups with cached skills. Update native plugins separately. OpenCode also gets the UTK hook with Focus and local character counts enabled. Use UTK_RAW for exact output. The Python helper runs without a launcher.

Edit defaults/skill-selection.md to change the shared policy. The installer backs up existing guides before changing them and stops on unmanaged or edited skill files. Use an isolated home with precreated provider directories for tests. Run `python test_selection.py` from the repository root.
