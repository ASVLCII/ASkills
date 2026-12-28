# Optional AS plugins

Each plugin has specialist skills. Each standalone folder combines the workflows for that topic. Choose either format per topic to avoid overlapping instructions.

| Plugin | Specialist skills | Standalone |
| --- | --- | --- |
| [AScode](plugins/ascode) | plan, build, debug, simplify, review, verify | [ascode](standalone/ascode) |
| [ASresearch](plugins/asresearch) | map, explain, sources, trends, jobs, inspect | [asresearch](standalone/asresearch) |
| [ASdesign](plugins/asdesign) | ui, audit, diagram, slides, motion, graphics, video | [asdesign](standalone/asdesign) |
| [ASwrite](plugins/aswrite) | ideas, draft, edit, marketing, script, video | [aswrite](standalone/aswrite) |

## Codex plugins

From the cloned ASkills repository, register the local marketplace once. Run only the add commands for plugins you want. If you already have an as-local marketplace pointing elsewhere, check its location before registering this checkout.

    codex plugin marketplace add .
    codex plugin add ascode@as-local
    codex plugin add asresearch@as-local
    codex plugin add asdesign@as-local
    codex plugin add aswrite@as-local

For standalone use, copy the entire selected directory from [standalone](standalone) into your agent's skills directory, including scripts. The core ASkills installers and archive remain separate.

## Helpers and limits

Use Python 3.11+ for the helpers and Git for baseline and verification checks. Run the following from the repository root to test the helpers in a temporary Git repository and check the standalone copies.

    python tests/companion_helpers.py

These skills guide the agent. They do not force it to run tools. AScode creates a temporary clone for baseline work. Its verification helper runs the command supplied to it, so use trusted commands only. It compares Git-visible files and HEAD. Check ignored inputs and environment changes separately. ASresearch relies on accessible sources. Design and video tools mentioned in the skills are separate dependencies.
