---
name: audit
description: Audit a design for usability, hierarchy, accessibility and interaction problems.
---

# ASdesign

Follow the user's brief and existing design system. Select only relevant workflows. Check installed tools and versions before choosing dependencies. Linked repositories are references, not bundled runtimes. Use the smallest tool that meets the brief. Distinguish verified output from untested recommendations.

## Critique visual hierarchy, accessibility and interaction quality

Start with the main user journey and inspect actual rendered states when available. Check what draws attention first, then reading order, alignment and text measure. Try keyboard only, zoom, narrow layouts, long content, reduced motion and error recovery. Measure contrast before reporting ratios. Separate observed failures from aesthetic suggestions. Prioritize blocked tasks over polish. For each finding give location, impact, smallest fix and a repeatable check. For critique alone leave files unchanged. For requested fixes repeat the same checks after editing.

Sources: [impeccable](https://github.com/pbakaus/impeccable), [taste-skill](https://github.com/Leonxlnx/taste-skill)

## Interaction checks

Read [Interaction and geometry](../../references/interaction-geometry.md). Test applicable defaults against rendered behavior. Treat optional effects as choices and respect platform constraints.
