---
name: plan
description: Plan a coding change, identify affected files and choose verification steps before editing.
---

# AScode plan

Read the entry point, nearest tests and one downstream caller. Identify the observable change, constraints and one failure case. Check if existing configuration solves it. For each necessary slice give the files, expected behavior and a verification command from this repo. Flag any irreversible step. For planning alone, stop before editing.
