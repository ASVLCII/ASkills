---
name: debug
description: Diagnose crashes, failing tests, regressions and unexpected software behavior.
---

# AScode debug

Capture the failing input, expected result and actual result. Find the closest passing example. Compare their paths at each boundary until the first divergence. Predict what a single probe would show if the hypothesis is true, then run it. Discard disproved hypotheses. For intermittent failures record frequency and conditions. When a fix is requested, add a regression check that fails on the old behavior, fix the cause and rerun both examples and adjacent tests. Report unresolved uncertainty.
