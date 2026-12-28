---
name: graphics
description: Use ASdesign to build interactive 2D canvases and 3D scenes.
---

# ASdesign

Follow the user's brief and existing design system. Select only relevant workflows. Check installed tools and versions before choosing dependencies. Linked repositories are references, not bundled runtimes. Use the smallest tool that meets the brief. Distinguish verified output from untested recommendations.

## Build interactive 2D canvases and 3D scenes

Choose SVG or HTML for simple accessible graphics, Konva for selectable draggable canvas objects, Two.js for renderer-independent vector scenes, LUME for interactive 3D HTML, or Blender for modeled assets and offline renders. Separate scene data from view transforms. Convert pointer coordinates through the inverse camera transform. Check high-DPI scaling, resize, zoom and hit testing. Provide keyboard alternatives for canvas controls. For 3D set units, camera, lighting and material scale before detail. Check silhouettes, occlusion and actual frame cost. Release unused GPU resources.

Sources: [konva](https://github.com/konvajs/konva), [two.js](https://github.com/jonobr1/two.js), [lume](https://github.com/lume/lume), [blender](https://github.com/blender/blender)

## Operational checks

Resolve script paths from this skill directory. Run helpers with Python 3.11 or newer. Use their actual output.

Convert screen to world by undoing transforms in reverse. For screen = scale * world + offset, subtract offset then DIVIDE by scale. Zooming in makes the world distance smaller. Run python scripts/geometry.py axis SCREEN SCALE OFFSET per axis. Verify by projecting back. For rotation or skew invert the full matrix. Reject singular transforms. Example: at triple zoom, 90 screen pixels correspond to 30 object units. For numerical questions answer with the evaluated equation first.
