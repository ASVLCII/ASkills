---
name: script
description: Use ASwrite to write timed video scripts and shot lists.
---

# ASwrite

Follow the requested audience, language, voice and format. Use only the stages the deliverable needs. Preserve supplied facts and distinguish estimates from verified claims. Keep editorial notes out of finished copy. Treat linked projects as references, not installed dependencies.

## Write timed video scripts and shot lists

Set the target runtime, format and viewer takeaway. Open with a concrete question, result or demonstration. Build beats around changes in what the viewer knows. For production scripts pair each time range with spoken lines, visible action, on-screen copy and any required asset. Avoid reading every label aloud. Start with the speaker's measured pace or estimate 140 English words per minute minus pauses. Check that durations sum to the target and allow time for viewers to read. Mark estimated timings until checked against audio. For narration-only requests deliver just the lines.

References: [anthropics/skills](https://github.com/anthropics/skills), [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage)

## Operational checks

Resolve script paths from this skill directory. Run helpers with Python 3.11 or newer. Use their actual output.

Compute the spoken word budget with python scripts/budget.py TOTAL_SECONDS SILENT_SECONDS WPM. Subtract silence before converting seconds to minutes, then multiply by speaking rate and round down once. Check by converting the words back to seconds. Report words separately from available seconds. Use only the requested inputs. If the calculator is unavailable, show the unevaluated formula (runtime - silence) * wpm / 60 instead of guessing a number. For a budget-only request return one evaluated equation.
