# Interaction and geometry

Apply these defaults where the platform supports them. Preserve the product's existing shapes and accessibility requirements.

- Separate surfaces by tone. Start dark themes near black and lift raised surfaces slightly. Start light themes off-white and reserve brighter whites for raised surfaces. Check text and control contrast in both themes.
- For nested rounded surfaces with uniform spacing, align corner centers. Add the edge-to-edge inset to the inner radius. A 16px radius inside a 4px inset gives a 20px outer radius. Prefer continuous curves where supported, with ordinary rounded corners as fallback. Keep square designs square.
- Keep controls visually compact. Aim for a 44 by 44 CSS pixel touch target even for a 28px icon button. Use platform equivalents, avoid overlapping targets and preserve visible keyboard focus.
- Drive slider fill and thumb from the same value. Keep both aligned through dragging and keyboard changes. Move one indicator between segments. Keep off switches visibly distinct from disabled controls, with subtle highlights where appropriate.
- Flip or shift menus at viewport edges. Constrain tall menus and keep the focused option reachable.

Use effects only when the interaction benefits. For floating menus, several faint shadows can suggest depth. The reference uses six layers at 1, 3, 6, 12, 24 and 48px vertical offsets. Keep the combined shadow restrained. For wheel pickers, rotate rows by distance from center. For dock magnification, let neighbors make room smoothly. For a deliberate hold action, fill slowly and drain quickly on early release. Provide an accessible alternative. For flipping cards, hide the reverse face and keep hidden controls out of keyboard navigation.

Verify applicable behavior at narrow widths, with touch and keyboard, and with reduced motion. Replace travel, magnification and rotation with direct state changes when motion is reduced. Keep feedback and confirmation safeguards intact.

[Reference video covering 14 UI details](https://video.twimg.com/amplify_video/2137921094531330048/vid/avc1/1080x1350/Kp56Jwj6N-lPAaLz.mp4?tag=29)
