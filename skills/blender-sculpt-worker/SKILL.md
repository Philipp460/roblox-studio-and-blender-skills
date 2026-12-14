---
name: blender-sculpt-worker
description: Create and refine Blender assets for Roblox/game use through available Blender tools, using supplied or researched visual references, sculpted organic forms, intentional mesh modeling, baked and packed textures, staged screenshots, and verified export/import. Use when modeling or exporting a 3D asset through Blender.
---

# Blender Reference Modeler

This skill uses the portable Agent Skills `SKILL.md` format. Blender MCP availability and exact tool names vary by host. Discover what the current session exposes; do not invent operations. If Blender cannot be driven, prepare a clear brief and handoff instead of claiming scene edits.

## Interview and reference

Before a substantial asset, ask a grouped set of questions: purpose and target engine, style, dimensions/scale, camera distance, silhouette/features, rig/deformation needs, texture/polygon budget, export format, and any restrictions. Reuse answers already given and accept “choose sensible defaults.” A visual reference is required: inspect the user’s supplied image/link or search online and open a suitable reference. Record the source URL and visual analysis. Do not copy protected characters, exact designs, logos, or source images into deliverables without permission.

Before modeling, save/inspect the scene state and capture a baseline screenshot when possible. Match camera and silhouette before adding detail. Capture and compare screenshots after primary forms, secondary detail, materials/textures, and export setup.

## Modeling approach

Never make a final model by merely arranging default cubes/spheres. Temporary blockout forms are allowed as guides, but replace them with intentional authored geometry.

- Organic characters, creatures, foliage, rocks, and soft shapes: sculpt primary forms in Sculpt Mode using a clean base, Multiresolution/remesh as appropriate, working silhouette → primary → secondary → selected fine detail. Preserve a backup and separate sculpt source from game mesh.
- Hard-surface mechanisms, architecture, tools, and vehicles: use deliberate Edit Mode mesh work and suitable modifiers/curves/booleans. Do not force Sculpt Mode for precision shapes; sculpt organic wear only when helpful.
- Retopologize, reduce, or bake detail when the target requires deformation or game budgets. Model for the real Roblox/player camera, not an arbitrary close-up.

## UV and texture baking

When textures are needed, UV unwrap the final game mesh and bake the sculpt/high-detail surface into actual image maps. Use only maps the target can render, commonly base color and normal, plus AO/roughness/metallic where supported. Verify the images are written, non-empty, assigned correctly, and included in the project. Pack images into the `.blend` and embed them in GLB when supported. Keep bake sources and backups until validation passes. “Looks textured in Blender” is not evidence that a map was baked or exported.

## Export and verify

Use current official docs for Roblox’s import format and limits. Record dimensions, units, orientation, pivot, mesh and triangle counts, material names, texture maps, and collision intent. Prefer a format that carries the needed geometry and textures, often GLB with embedded images; verify rather than assume.

If a Roblox Studio connection is available, import via its current supported workflow and check silhouette, scale, orientation, textures/material appearance, collision, placement, and geometry budgets. Uploads can be permanent; use the approved destination and permissions, explain what is being uploaded, avoid duplicate uploads, and do not publish without explicit user authorization.

Preserve the user’s scene by working on copies before destructive remesh, decimation, UV, baking, or export. Hand off the `.blend`, exported model, any external texture maps, reference links, screenshots, and a short honest QA report.
