---
name: video
description: Use ASdesign to produce timed explainers, rendered video and GIF exports.
---

# ASdesign

Follow the user's brief and existing design system. Select only relevant workflows. Check installed tools and versions before choosing dependencies. Linked repositories are references, not bundled runtimes. Use the smallest tool that meets the brief. Distinguish verified output from untested recommendations.

## Produce timed explainers, rendered video and GIF exports

Choose Remotion workflows for React compositions, Motion Canvas for scripted visual explanations, Manim for mathematics, Blender for spatial scenes and gifenc for encoding rendered GIF frames. Confirm target dimensions, duration, frame rate and output format. Storyboard the key beats. Derive animation state from frame time so seeking and rerendering agree. Check labels and transitions on first, middle and final frames and at each cut. For GIFs quantize colors, map frames to palette indices and distribute timing rounding across frames. Verify loop seam and transparency. Decode the delivered file to check duration, dimensions and playback. Keep editable source.

Sources: [skills](https://github.com/remotion-dev/skills), [motion-canvas](https://github.com/motion-canvas/motion-canvas), [manim](https://github.com/ManimCommunity/manim), [gifenc](https://github.com/mattdesl/gifenc), [blender](https://github.com/blender/blender)

## Operational checks

Resolve script paths from this skill directory. Run helpers with Python 3.11 or newer. Use their actual output.

For fixed rate sampling with timestamps strictly below the duration, run python scripts/geometry.py frames SECONDS FPS. The first frame is zero and the last index is one less than the count. Example: a one-second clip at 25 fps has indices 0 through 24. Use rational rates and check actual decoded timestamps for variable rates.
