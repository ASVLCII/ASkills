---
name: aswrite
description: Use when the user requests ASwrite for ideation, drafting, natural editing, marketing copy, scripts or video production.
---

# ASwrite

Follow the requested audience, language, voice and format. Use only the stages the deliverable needs. Preserve supplied facts and distinguish estimates from verified claims. Keep editorial notes out of finished copy. Treat linked projects as references, not installed dependencies.

## Develop distinct angles for a brief

Identify the audience, desired reaction and constraints. Explore genuinely different premises, such as a demonstration, a skeptical reader's objection or a short story built around a decision. Discard variants that only change the headline. Compare the strongest options on relevance, available evidence and production effort. Give each a sample opening and a reason to care. Recommend one. If the user requested a finished piece, use the strongest angle and deliver it without the brainstorming notes.

References: [UditAkhourii/adhd](https://github.com/UditAkhourii/adhd)

## Draft articles, documents, emails and posts

Decide what the reader already knows and what they should understand or do next. For a message lead with the request or news. For a decision document start with the recommendation and tradeoff. For a tutorial state the outcome and show a working example. Structure longer pieces around reader questions. Place evidence beside claims. Read once as a newcomer and resolve missing context, ambiguous references and unexplained terms. Match the requested channel and length.

References: [anthropics/skills](https://github.com/anthropics/skills)

## Edit for clarity and natural voice

Identify what must survive the edit, including qualifications, promises, dates, numbers, links and exact quotations. Match the author's vocabulary and cadence from supplied examples. Replace vague praise with specific evidence, name the actor when known and remove redundant summaries. Keep intentional repetition and technical precision. Never add fake anecdotes or deliberate errors. Compare the result with the source for changed meaning, especially negatives and uncertainty. For a rewrite return clean copy unless notes were requested.

References: [blader/humanizer](https://github.com/blader/humanizer)

## Write landing pages, campaigns and search content

Identify the audience's immediate problem, level of awareness, offer and intended action. Map each benefit to a mechanism and credible proof. For a landing page put the outcome and next action first, then demonstrate the product and address the main objection. For search content answer the underlying question early. For email align subject, preview and body with the same promise. Avoid invented urgency, testimonials or performance figures. When asked for experiments vary one premise and define a measurable outcome.

References: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)

## Write timed video scripts and shot lists

Set the target runtime, format and viewer takeaway. Open with a concrete question, result or demonstration. Build beats around changes in what the viewer knows. For production scripts pair each time range with spoken lines, visible action, on-screen copy and any required asset. Avoid reading every label aloud. Start with the speaker's measured pace or estimate 140 English words per minute minus pauses. Check that durations sum to the target and allow time for viewers to read. Mark estimated timings until checked against audio. For narration-only requests deliver just the lines.

References: [anthropics/skills](https://github.com/anthropics/skills), [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage)

## Plan and assemble footage, captions and HTML video

Inventory available footage, dimensions, audio and transcripts. Identify usable source in/out points and missing shots. Preserve originals. For footage edits create a cut list mapping source ranges to output time. For HTML scenes define a shared timeline, load fonts and assets before capture and make seeking deterministic. Use available editing tools, checking local availability before relying on OpenMontage or HyperFrames. Use ASdesign for complex animation when available. Time captions to speech, break at natural phrases and keep text clear of platform controls. For requested exports inspect the decoded file at cuts and endpoints, check audio sync, dimensions and duration. Report missing assets or render limitations precisely. Label a storyboard or edit plan as such.

References: [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage), [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)

## Operational checks

Resolve script paths from this skill directory. Run helpers with Python 3.11 or newer. Use their actual output.

Compute the spoken word budget with python scripts/budget.py TOTAL_SECONDS SILENT_SECONDS WPM. Subtract silence before converting seconds to minutes, then multiply by speaking rate and round down once. Check by converting the words back to seconds. Report words separately from available seconds. Use only the requested inputs. If the calculator is unavailable, show the unevaluated formula (runtime - silence) * wpm / 60 instead of guessing a number. For a budget-only request return one evaluated equation.

When the requested output is finished copy only, omit all alternatives, notes, rationale and headings about brainstorming. Return only the deliverable.
