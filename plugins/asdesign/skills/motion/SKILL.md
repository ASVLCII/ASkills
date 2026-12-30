---
name: motion
description: Design interface animations, gestures, transitions and live value changes.
---

# ASdesign

Follow the user's brief and existing design system. Select only relevant workflows. Check installed tools and versions before choosing dependencies. Linked repositories are references, not bundled runtimes. Use the smallest tool that meets the brief. Distinguish verified output from untested recommendations.

## Animate interface transitions, gestures and live values

Identify the state change the viewer must understand. Define start, end, trigger and interruption behavior. Prefer existing primitives or CSS for simple transitions. Choose Motion for layout changes and gestures, Anime.js for coordinated DOM or SVG timelines, Lottie Web for supplied compatible animation data, Ola for frequently retargeted numbers, or Shifty for custom tween values. Keep displayed numbers separate from authoritative state. Use one owner per animated property. Stop work on unmount, preserve focus, and provide an immediate reduced-motion state. Test rapid reversal, repeated triggers, background resume and final values.

Sources: [motion](https://github.com/motiondivision/motion), [anime](https://github.com/juliangarnier/anime), [lottie-web](https://github.com/airbnb/lottie-web), [ola](https://github.com/franciscop/ola), [shifty](https://github.com/jeremyckahn/shifty)

## Operational checks

When reduced motion is enabled, cancel pending transitions and apply the latest state immediately. Ignore stale completion callbacks.

## Interaction checks

Read [Interaction and geometry](../../references/interaction-geometry.md). Check continuity, cancellation, synchronized feedback and reduced motion.
