---
name: asdesign
description: Use when the user requests ASdesign for interfaces, design audits, diagrams, slides, motion, graphics or video.
---

# ASdesign

Follow the user's brief and existing design system. Select only relevant workflows. Check installed tools and versions before choosing dependencies. Linked repositories are references, not bundled runtimes. Use the smallest tool that meets the brief. Distinguish verified output from untested recommendations.

## Design responsive interfaces and agent activity views

Identify the primary action, audience, content density and most important real data. Inspect existing components, tokens and references. Choose a type hierarchy, spacing rhythm and one distinctive visual decision grounded in the product. Build with realistic long labels and real interactions. Keep the primary task visible at narrow widths. For agent interfaces, use AffectUI patterns for nested runs and tool results. Show current status, duration, cancellation and recovery, with sensitive inputs redacted and raw details collapsed. Test empty, pending, success and failure states, keyboard order and focus restoration.

Sources: [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [taste-skill](https://github.com/Leonxlnx/taste-skill), [affectui](https://github.com/flohoeller/affectui)

## Critique visual hierarchy, accessibility and interaction quality

Start with the main user journey and inspect actual rendered states when available. Check what draws attention first, then reading order, alignment and text measure. Try keyboard only, zoom, narrow layouts, long content, reduced motion and error recovery. Measure contrast before reporting ratios. Separate observed failures from aesthetic suggestions. Prioritize blocked tasks over polish. For each finding give location, impact, smallest fix and a repeatable check. For critique alone leave files unchanged. For requested fixes repeat the same checks after editing.

Sources: [impeccable](https://github.com/pbakaus/impeccable), [taste-skill](https://github.com/Leonxlnx/taste-skill)

## Explain architecture, decisions and processes visually

Write the one question the diagram answers. Extract entities and labelled relations from evidence. For architecture follow a real request across boundaries, marking inferred links and ownership. Use a sequence for time, a flow for decisions, a dependency graph for coupling, or aligned columns for comparison. Lay out the main path first. Keep exceptions secondary and labels on their edges. Provide an overview before interactive drill-down. Preserve editable source and a readable static fallback. Check every arrow against the evidence, then inspect crossings, clipping and label legibility at delivery size.

Sources: [archify](https://github.com/tt-a1i/archify), [diagram-design](https://github.com/cathrynlavery/diagram-design)

## Build editable slide decks and visual narratives

Identify the decision and audience. Outline a claim and supporting visual per slide. Establish a grid, type scale and master layouts. Route deck creation through available presentation tooling. Prefer native text, charts and editable shapes. Keep citations with claims, and detail in notes. Render every slide, inspect thumbnails for rhythm and full-size views for overflow, collisions and contrast. Reopen the exported file and check representative elements remain editable. Disclose any flattened sections.

Sources: [ppt-master](https://github.com/hugohe3/ppt-master), [diagram-design](https://github.com/cathrynlavery/diagram-design)

## Animate interface transitions, gestures and live values

Identify the state change the viewer must understand. Define start, end, trigger and interruption behavior. Prefer existing primitives or CSS for simple transitions. Choose Motion for layout changes and gestures, Anime.js for coordinated DOM or SVG timelines, Lottie Web for supplied compatible animation data, Ola for frequently retargeted numbers, or Shifty for custom tween values. Keep displayed numbers separate from authoritative state. Use one owner per animated property. Stop work on unmount, preserve focus, and provide an immediate reduced-motion state. Test rapid reversal, repeated triggers, background resume and final values.

Sources: [motion](https://github.com/motiondivision/motion), [anime](https://github.com/juliangarnier/anime), [lottie-web](https://github.com/airbnb/lottie-web), [ola](https://github.com/franciscop/ola), [shifty](https://github.com/jeremyckahn/shifty)

## Build interactive 2D canvases and 3D scenes

Choose SVG or HTML for simple accessible graphics, Konva for selectable draggable canvas objects, Two.js for renderer-independent vector scenes, LUME for interactive 3D HTML, or Blender for modeled assets and offline renders. Separate scene data from view transforms. Convert pointer coordinates through the inverse camera transform. Check high-DPI scaling, resize, zoom and hit testing. Provide keyboard alternatives for canvas controls. For 3D set units, camera, lighting and material scale before detail. Check silhouettes, occlusion and actual frame cost. Release unused GPU resources.

Sources: [konva](https://github.com/konvajs/konva), [two.js](https://github.com/jonobr1/two.js), [lume](https://github.com/lume/lume), [blender](https://github.com/blender/blender)

## Produce timed explainers, rendered video and GIF exports

Choose Remotion workflows for React compositions, Motion Canvas for scripted visual explanations, Manim for mathematics, Blender for spatial scenes and gifenc for encoding rendered GIF frames. Confirm target dimensions, duration, frame rate and output format. Storyboard the key beats. Derive animation state from frame time so seeking and rerendering agree. Check labels and transitions on first, middle and final frames and at each cut. For GIFs quantize colors, map frames to palette indices and distribute timing rounding across frames. Verify loop seam and transparency. Decode the delivered file to check duration, dimensions and playback. Keep editable source.

Sources: [skills](https://github.com/remotion-dev/skills), [motion-canvas](https://github.com/motion-canvas/motion-canvas), [manim](https://github.com/ManimCommunity/manim), [gifenc](https://github.com/mattdesl/gifenc), [blender](https://github.com/blender/blender)

## Operational checks

Resolve script paths from this skill directory. Run helpers with Python 3.11 or newer. Use their actual output.

Convert screen to world by undoing transforms in reverse. For screen = scale * world + offset, subtract offset then DIVIDE by scale. Zooming in makes the world distance smaller. Run python scripts/geometry.py axis SCREEN SCALE OFFSET per axis. Verify by projecting back. For rotation or skew invert the full matrix. Reject singular transforms. Example: at triple zoom, 90 screen pixels correspond to 30 object units. For numerical questions answer with the evaluated equation first.

For fixed rate sampling with timestamps strictly below the duration, run python scripts/geometry.py frames SECONDS FPS. The first frame is zero and the last index is one less than the count. Example: a one-second clip at 25 fps has indices 0 through 24. Use rational rates and check actual decoded timestamps for variable rates.

For software dependency diagrams run python scripts/edges.py with a JSON array on stdin. Each record has from, to, status and evidence. Set status to confirmed only when direct evidence is cited. Language like might, may or possibly means uncertain. Every uncertain link needs an explicit inferred label or a dashed edge with a legend. Keep a separate evidence status per edge. For example, if a service definitely reads a cache and possibly reads a database, only the cache arrow is solid.

When reduced motion is enabled, cancel pending transitions and apply the latest state immediately. Ignore stale completion callbacks.
