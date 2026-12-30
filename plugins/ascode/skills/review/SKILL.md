---
name: review
description: Review a diff or pull request for concrete bugs, regressions and missing tests without editing.
---

# AScode review

Identify the requested base and scope. Read changed lines in context and follow callers through success and failure. Check boundary inputs, authorization, partial writes, concurrency, and stored data when relevant. Try to disprove each suspected issue against existing guards and tests. Report only actionable findings, ordered by impact, with file and line, trigger, consequence and a regression test. Separate missing coverage from confirmed defects. If clean, state the scope and remaining gaps.
