# Optional AS plugins

Choose one format per topic to avoid duplicate instructions. Plugins offer separate skills. Standalone folders combine them.

| Plugin | Specialist skills | Standalone |
| --- | --- | --- |
| [AScode](plugins/ascode) | plan, build, debug, simplify, review, verify | [ascode](standalone/ascode) |
| [ASresearch](plugins/asresearch) | map, explain, sources, trends, jobs, inspect | [asresearch](standalone/asresearch) |
| [ASdesign](plugins/asdesign) | ui, audit, diagram, slides, motion, graphics, video | [asdesign](standalone/asdesign) |
| [ASwrite](plugins/aswrite) | ideas, draft, edit, marketing, script, video | [aswrite](standalone/aswrite) |
| [ASK](plugins/ask) | rule-maker, define-success, empirical-research, decision-log, decide | [ask](standalone/ask) |

## Codex plugins

Check where any existing `as-local` marketplace points first. Register the ASkills checkout once from its root, then add only the plugins you want.

    codex plugin marketplace add .
    codex plugin add ascode@as-local
    codex plugin add asresearch@as-local
    codex plugin add asdesign@as-local
    codex plugin add aswrite@as-local
    codex plugin add ask@as-local

For standalone use, copy the entire selected directory from [standalone](standalone) into your agent's skills directory, including scripts. The core ASkills installers and archive remain separate.

## Helpers and limits

With Python 3.11+ and Git, run this from the repo root to check the standalone copies and test helpers in a temporary repo.

    python tests/companion_helpers.py

**Use only trusted commands.** AScode runs them during verification. It compares HEAD and Git-visible files. Check ignored inputs and environment changes separately. Baselines use a temporary clone.

Skills guide tool use without enforcing it. ASresearch needs accessible sources. Design and video tools install separately.

## ASK

Use `$ask` for the combined workflow or `$ask:decide` for a specific decision. ASK reuses current project decisions, investigates answerable questions and acts on reversible choices. It asks when authority is missing or a consequential tradeoff remains unresolved.

ASK reads existing project guidance first. Its fallback files are `.ask/principles.md`, `.ask/goals.md` and `.ask/decisions.md`. These are project files, so review them before sharing. Installation alone creates none of them. The optional classifier uses facts supplied by the agent and cannot grant permission. Run `python tests/ask.py` to check it.
