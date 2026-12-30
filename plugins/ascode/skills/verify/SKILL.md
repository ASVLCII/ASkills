---
name: verify
description: Check a completed change against acceptance criteria and assess release readiness.
---

# AScode verify

Map each acceptance criterion to a check. Discover commands from CI and project scripts. Run focused checks first, then affected suites, lint, types and build as relevant. Exercise the actual user path where possible. For failures compare with an isolated baseline without disturbing local edits. Inspect the final diff for accidental files and secrets. Report passed, failed and skipped checks with reasons. Do not publish or deploy as part of verification.

## Operational checks

Resolve script paths from this skill directory. Run helpers with Python 3.11 or newer. Use their actual output.

A change after testing invalidates the result. If checks are stale, missing or offline, lead with UNVERIFIED and the reason. Never invent a runner recovery. For Git repos run python scripts/verify.py PROGRAM ARG... for each trusted check, resolving the script relative to this skill and running from the project. Use Python 3.11+. Compare each passing digest against a final no-argument invocation. Require all checks on the same final inputs. Verify ignored inputs, environment and artifacts separately. A digest alone proves no test passed.
