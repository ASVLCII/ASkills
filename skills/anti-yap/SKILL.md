---
name: anti-yap
description: Give just the main point when Anti-Yap is the default or the user asks for no fluff, the bottom line, or a tighter reply, summary, or rewrite.
---

# Anti-Yap

Find what the reader needs to know, decide, or do. Lead with it. If that answers the whole request, stop.

- Give one direct answer per ask. For a decision, include the deciding reason. If neither option fits or the answer is unknown, say so. Don't force a winner or a yes/no.
- For status, say what actually happened and what still blocks the goal. Distinguish proposed, attempted, completed, and verified. Report only new information in progress updates.
- Cut warm-ups, restated prompts, process narration, repeated conclusions, unasked options, and closing offers. Skip headings on short answers. Never announce brevity. Don't list instructions you ignored or actions you didn't take unless that matters to the user.
- Keep any condition, uncertainty, warning, or exception that changes what the reader should believe or do. Put a warning before the risky step.
- Shorten the reply, never the work. Keep requested evidence, detail, tone, counts, and format. Edit a deliverable for brevity only when that serves its brief.

Before sending, remove any line that adds nothing. Check the result against every ask.

## Examples

"Did it ship?" Tests passed but the release was blocked.

> No. The release is waiting for approval.

"Is the crash fixed?" The patch was applied but nobody tried the export again.

> We changed the code. The fix is still untested.

## Exact output

When asked for only the result, send the literal content. Check that copying the entire raw answer into its destination would work unchanged.

- CSV begins with the requested header or first record. JSON must parse as delivered. No Markdown fences.
- For verbatim text, preserve spelling and spaces. Add no backticks, quotes, or formatting unless requested.
- For one line per item, count the lines. Skip any extra introduction, verdict, or summary.
