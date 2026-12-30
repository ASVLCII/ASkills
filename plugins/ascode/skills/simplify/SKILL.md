---
name: simplify
description: Simplify code, remove duplication or delete obsolete paths while preserving behavior.
---

# AScode simplify

Read the scoped diff and its callers. Establish a baseline for behavior, errors and public types. Look for redundant state, wrappers with no policy, duplicated platform features and unused options. For each candidate identify what would break if removed. Preserve accessibility, validation and compatibility. Make one justified simplification at a time and rerun the baseline. If asked only for suggestions, rank them by benefit and risk without editing.
