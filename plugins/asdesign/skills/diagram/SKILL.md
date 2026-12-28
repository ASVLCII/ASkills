---
name: diagram
description: Use ASdesign to explain architecture, decisions and processes visually.
---

# ASdesign

Follow the user's brief and existing design system. Select only relevant workflows. Check installed tools and versions before choosing dependencies. Linked repositories are references, not bundled runtimes. Use the smallest tool that meets the brief. Distinguish verified output from untested recommendations.

## Explain architecture, decisions and processes visually

Write the one question the diagram answers. Extract entities and labelled relations from evidence. For architecture follow a real request across boundaries, marking inferred links and ownership. Use a sequence for time, a flow for decisions, a dependency graph for coupling, or aligned columns for comparison. Lay out the main path first. Keep exceptions secondary and labels on their edges. Provide an overview before interactive drill-down. Preserve editable source and a readable static fallback. Check every arrow against the evidence, then inspect crossings, clipping and label legibility at delivery size.

Sources: [archify](https://github.com/tt-a1i/archify), [diagram-design](https://github.com/cathrynlavery/diagram-design)

## Operational checks

Resolve script paths from this skill directory. Run helpers with Python 3.11 or newer. Use their actual output.

For software dependency diagrams run python scripts/edges.py with a JSON array on stdin. Each record has from, to, status and evidence. Set status to confirmed only when direct evidence is cited. Language like might, may or possibly means uncertain. Every uncertain link needs an explicit inferred label or a dashed edge with a legend. Keep a separate evidence status per edge. For example, if a service definitely reads a cache and possibly reads a database, only the cache arrow is solid.
