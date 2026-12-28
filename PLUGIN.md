# ASkills plugin

Download the [release archives](https://github.com/ASVLCII/ASkills/releases/tag/v1.0.0). The optional Superpowers archive repackages [Jesse Vincent's Superpowers](https://github.com/obra/superpowers) 7.1.0 under its original MIT license. It contains the skills and local marketplace metadata. Extract it separately and run the same commands from its folder with `superpowers@superpowers-local` instead of `askills@askills-local`. Skip it if you already have Superpowers installed.

Extract the whole ZIP and keep the folder in place. Open a terminal in the extracted folder. Choose one installation method per host to avoid duplicate skills.

## Codex CLI

    codex plugin marketplace add .
    codex plugin add askills@askills-local

## Claude Code

    claude plugin marketplace add .
    claude plugin install askills@askills-local

## Use it

Start a fresh agent session. Choose the askills guide from the skill picker or say "Use ASkills to decide whether this old draft is worth finishing." See GUIDE.md for the selection rules. The seven skills also work individually.

Installation makes the skills available. To apply the reply rules to every message, copy the contents of plugins/askills/defaults/reply-style.md into your host's global instructions once. To encourage automatic selection, add "Use the askills guide for mixed requests and choose only the skills needed." Existing ASkills defaults can stay in place.

T3 Code uses the selected provider's plugin support. For OpenCode or another host that reads Markdown skills, use the skills inside plugins/askills/skills or the [cross-provider installer](https://github.com/ASVLCII/ASkills). Avoid overwriting existing same-name folders. The plugin has no background service, hooks, API keys or automatic updates.

## Update or remove

Remove askills@askills-local through the provider's plugin manager before replacing the extracted files and reinstalling. Remove any instructions you added separately. If a skill is missing, check that the marketplace folder still includes its hidden directories and that T3 hasn't disabled the skill.
