---
name: unit3d
description: Build a chibi character from four A-Pose images in the Unit project using Blender MCP. Use when asked to model a named Unit character and export separate Head and Body assets.
---

Run `$unit3d LadyZhen` with the requested character name or A-Pose folder. Resolve the character directory in the current Unit project or C:/Prjs/ToonTinyUnits. If ambiguous, ask which character. Read applicable AGENTS.md.

Inspect Front.png, Left.png, Right.png and Back.png in the character's A-Pose directory before modeling. Report missing views. Match front proportions and colors, profile depth and rear construction. Preserve asymmetric details in consistent world positions. For LadyZhen retain the open loop of the high purple bun, gold phoenix pin with turquoise beads, half-open eyes, slight smile, long layered hair, pale blue flared dress, deep teal hanging sleeves, gold edging, navy sash and jade pendant with tassel.

Use Blender MCP for all modeling, rendering and export. Notify the user before switching methods if disconnected. Protect unrelated scene work and preserve earlier versions of existing outputs.

Build volumetric meshes in the illustrated A-pose, Z up, origin at floor center, aligned parts with applied rotation and scale. Target about 3,000 vertices total, roughly 1,800 Head including hair and ornaments and 1,200 Body including neck, clothing and accessories. Prioritize silhouette and smooth curves, clean joint loops and correct normals. Avoid internal duplicates, flat image cutouts and excess subdivision. No rig or animation unless requested.

UV unwrap both parts onto one 1024x1024 atlas. Paint small facial details, colored outlines, flat colors and crisp cel shadows matching the references. Use Unity-compatible textured materials.

Under the character directory save Model/{Name}Head.blend, Model/{Name}Body.blend and matching individual FBX files plus Model/{Name}_Texture.png. Verify exported parts align when reimported together. Render orthographic Front, Back, Left, Right and a three-quarter preview into Preview/. Compare with references, correct visible discrepancies and rerender. Show previews, report actual vertex and triangle counts per part and total, file links, remaining differences and any unverified steps.
