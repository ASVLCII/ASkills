---
name: ascode
description: Use when the user requests AScode for a feature, bug fix, refactor, or code review. Combines focused design, reuse, behavior tests, debugging, and verification.
---

# AScode

Follow the project instructions and preserve existing user edits. For a review request, report findings without editing. For implementation, carry the change through verification. Keep routine decisions local. Skip ceremony for small edits.

## Establish the behavior

- Trace one concrete input from the caller to the observable result. Read the nearest tests, project commands, and current diff. Identify what must stay unchanged.
- Turn vague goals into a check. For speed, capture a baseline on the same workload. For a refactor, pin current behavior. For a feature, pick a success case and the most consequential failure case.
- Resolve questions from the repo first. Ask only when different answers materially change the contract, data safety, or scope. State consequential assumptions.
- For changes spanning components, order the work into small end-to-end slices. Start with the slice that tests the riskiest assumption. Give each slice a check.

## Choose the smallest complete solution

Check whether existing configuration, a native capability, a project helper, or an installed dependency already meets the contract. Follow real call sites to confirm edge cases. Prefer the simplest option that preserves accessibility, compatibility, security, and failure behavior. Add a dependency only for a concrete gap.

Keep related logic behind a small interface expressed in the project's own terms. Avoid new layers for hypothetical callers. Leave unrelated cleanup alone.

## Work one behavior at a time

- **Bug**. Reproduce it. Compare a working path with the failing path. Trace back to the first incorrect value or decision. Test one explanation at a time. If a fix fails, revisit the evidence before adding another change.
- **Feature**. Exercise the public interface with one example. Where practical, watch a focused test fail for the expected reason, implement enough to pass, then simplify while green. Repeat for the next behavior. Avoid tests tied to private call order.
- **Refactor**. Run characterization checks first. Separate moving code from changing behavior. Check downstream callers after each interface change.
- If automation is impractical, use a repeatable manual check and record what was actually observed.

## Review and verify

Read the final diff alongside affected callers. Trace one failure through the change. Check relevant risks such as untrusted inputs, permission boundaries, partial writes, retries, and compatibility with persisted data. Remove unused code introduced by this task. Keep safeguards even when they cost lines.

Run focused checks first, then the relevant project tests, lint, type checks, and build according to impact. Recheck after the last edit. Distinguish existing failures from regressions using a baseline when available. Never claim a check passed without its result.

For reviews, lead with concrete findings ordered by impact, locations, triggers, and consequences. For implementation, summarize the outcome, evidence, and remaining uncertainty. Respect the user's publishing and delegation preferences.

## Operational checks

Resolve script paths from this skill directory. Run helpers with Python 3.11 or newer. Use their actual output.

A clean baseline requires exactly one preparation step: clone the committed revision into a separate temporary directory. The original checkout is read-only throughout. Run python scripts/baseline.py [commit] from the repo with the absolute script path, then build in the printed folder. Local modifications stay in place at all times, including during preparation. If isolation fails, stop the baseline measurement. Example plan: I will build a temporary clone of HEAD, leaving your edits in place.

A change after testing invalidates the result. If checks are stale, missing or offline, lead with UNVERIFIED and the reason. Never invent a runner recovery. For Git repos run python scripts/verify.py PROGRAM ARG... for each trusted check, resolving the script relative to this skill and running from the project. Use Python 3.11+. Compare each passing digest against a final no-argument invocation. Require all checks on the same final inputs. Verify ignored inputs, environment and artifacts separately. A digest alone proves no test passed.
