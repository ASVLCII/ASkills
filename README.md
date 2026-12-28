# ASkills

[AScode, ASresearch, ASdesign and ASwrite](COMPANIONS.md) are optional plugins with 25 specialist skills and four standalone alternatives.

[UTK — Ultimate Token Killer](UTK/README.md) is an optional companion for reducing agent context. It also has a [standalone repository](https://github.com/ASVLCII/UTK).

[Choose a skill](skills/askills/SKILL.md) · [Plugin setup](PLUGIN.md)

Run `python package_plugin.py` with Python 3.9+ to build `ASkills-plugin.zip`. The archive contains a local marketplace, seven skills, the ASkills selection guide and optional reply defaults.

Universal agent skills that work with any capable model, provider, or operating system. Plain Markdown, no dependencies.

Seven skills, built from the ideas in [TStack](https://github.com/t3dotgg/tstack) and generalized so they are not tied to one agent, model, forge, or workflow:

| Skill | What it does |
| --- | --- |
| `simple-dimple` | Answers in plain, short, easy-to-scan language. |
| `anti-yap` | Keeps only the main point and cuts filler, repetition, and unasked extras. |
| `reconcile` | Checks whether older work still deserves to exist: keep, update, rework, replace, or retire. |
| `review-loop` | Runs bounded rounds of review, verification, fixes, and rechecks. |
| `resume` | Rebuilds context from whatever evidence exists and finds the next useful action. |
| `council` | Examines a decision from independent perspectives without silently editing the work. |
| `takeover` | Finishes work inherited from a person, another agent, or an earlier attempt. |

The cross-provider installers set `simple-dimple` and `anti-yap` as the default reply style in supported instruction files. Plugin-only installs leave your global rules alone.

## Install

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

The installer is idempotent. It only manages its own marked block (`askills:default`) inside instruction files, so your existing instructions stay intact.

## What gets installed where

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

The text in [defaults/reply-style.md](defaults/reply-style.md) is written into each provider's global instructions file inside an `askills:default` block:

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

T3 Code has no single global "custom instructions" setting shared by every provider: each agent loads its own files, so the installer writes each documented location. Skills are enabled by default in T3 Code, so nothing needs to be turned on in **Settings → Tools**.

Two T3 providers are not covered by files:

- **Muse Code** loads its own skills and does not show them in the `$` menu.
- **Third-party ACP agents** get skills from the agent itself.

For those, paste [defaults/reply-style.md](defaults/reply-style.md) into whatever global instruction mechanism they provide. If your Cursor or Grok Build version ignores home rule files, paste the same text into its User Rules.

## Manual install

- **User-wide, shared standard:** copy the folders under `skills/` into `~/.agents/skills/`. Claude Code also needs them in `~/.claude/skills/`.
- **One project only:** copy the folders under `skills/` into `.agents/skills/` in that repository (or `.claude/skills/` for Claude Code).
- **New provider or custom folder:** point its skill directory at the same folders, or copy them in.

Each skill is a normal Agent Skills folder: a `SKILL.md` with `name` and `description` frontmatter, plus an optional `agents/openai.yaml` for Codex UI labels that other tools ignore.

## Using the skills

- Invoke by name: `$council Should we rewrite the API?`, `$reconcile Is this migration plan still right?`
- Combine skills: `$council $simple-dimple Should I switch to Linux?`
- `simple-dimple` and `anti-yap` apply automatically to every reply once installed. A request for a different style, format, or level of detail still wins.
- Remove the default by deleting the `askills:default` blocks (or running the installer with `-Uninstall` / `--uninstall`).

## Why these are universal

- No required model, provider, tool, or operating system. Each skill uses whatever capabilities exist in the current environment.
- Missing checks are reported as not run, blocked, failed, or passed. They are never invented, and "couldn't reproduce" requires actually trying.
- No GitHub-only or shell-only assumptions in the core procedures.
- Shortening a reply never removes warnings, uncertainty, or facts that change the decision.
- Permissions are respected: a request to review or catch up does not authorize publishing, closing, or force-pushing anything.

## Tests

`tests/` holds 64 stress-test prompts with expected behavior across replies (`replies.md`), handoffs (`handoffs.md`), decisions (`decisions.md`), and combined or literal-format cases (`combinations.md`). See [tests/README.md](tests/README.md). Run them against any model to check how well it follows the skills.

## Credits and license

Inspired by [TStack](https://github.com/t3dotgg/tstack). Released under the [MIT License](LICENSE).
