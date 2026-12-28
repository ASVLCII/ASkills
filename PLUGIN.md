# ASkills plugin

Download the [release ZIP](https://github.com/ASVLCII/ASkills/releases/tag/v1.0.0), extract it and keep the folder in place. Run one set of commands per host from that folder to avoid duplicate skills.

## Codex CLI

    codex plugin marketplace add .
    codex plugin add askills@askills-local

## Claude Code

    claude plugin marketplace add .
    claude plugin install askills@askills-local

## Use it

Start a fresh session. Pick a skill or ask "Use ASkills to decide whether this old draft is worth finishing." See `GUIDE.md` for selection rules.

The plugin leaves global instructions alone. Skip defaults you already have.

- For every reply, copy `plugins/askills/defaults/reply-style.md` into global instructions.
- For automatic selection, add "Use the askills guide for mixed requests and choose only the skills needed."

T3 Code uses your provider's plugin support. For OpenCode and other Markdown hosts, use `plugins/askills/skills` or the [cross-provider installer](https://github.com/ASVLCII/ASkills). Avoid overwriting same-name folders.

## Optional Superpowers archive

Skip this if already installed. The separate ZIP includes [Jesse Vincent's Superpowers](https://github.com/obra/superpowers) 7.1.0 skills and local marketplace metadata under the original MIT license. Extract it separately. Run the commands above from its folder, replacing `askills@askills-local` with `superpowers@superpowers-local`.

## Update or remove

The plugin has no automatic updates, background service, hooks or API keys. Remove `askills@askills-local` in the provider's plugin manager before replacing files and reinstalling. Remove custom instructions separately.

Missing skill? Check the extracted folder for hidden directories and confirm T3 has the skill enabled.
