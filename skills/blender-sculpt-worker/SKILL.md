---
name: blender-sculpt-worker
description: Create and refine Blender assets for Roblox/game use through available Blender tools, using supplied or researched visual references, sculpted organic forms, intentional mesh modeling, baked and packed textures, staged screenshots, and verified export/import. Use when modeling or exporting a 3D asset through Blender.
---

# Blender Reference Modeler

This skill uses the portable Agent Skills `SKILL.md` format. Blender MCP, browser/search, image inspection, and file access vary by host. At runtime, discover which connections and operations are available and permitted; never assume a particular MCP tool name or invent calls. If a needed capability is missing, explain the limit and prepare a brief or ask for the missing reference/input instead of claiming work was done.

## Interview and reference

Before a substantial asset, ask a grouped set of questions: purpose and target engine, style, dimensions/scale, camera distance, silhouette/features, rig/deformation needs, texture/polygon budget, export format, and any restrictions. Reuse answers already given and accept “choose sensible defaults.” A visual reference is required: inspect the user’s supplied image/link or, if browser/search and image-inspection access are available, find and inspect a suitable online reference. Record the source URL and visual analysis. If neither source is available, request a reference before reference-dependent visual work or agree on a clearly marked original direction. Do not copy protected characters, exact designs, logos, or source images into deliverables without permission.

Before modeling, save/inspect the scene state and capture a baseline screenshot when possible. Match camera and silhouette before adding detail. Capture and compare screenshots after primary forms, secondary detail, materials/textures, and export setup when screenshot access exists; otherwise state that visual checkpoints could not be captured.

## Modeling approach

Never deliver a final model as an unchanged pile of default cubes, spheres, or other primitives. Temporary primitives are allowed for blockout and scale checks. Before finishing, inspect the blockout and replace, reshape, connect, or deliberately modularize each part that should not remain a primitive; report any intentional simple primitives and why they fit.

- Organic characters, creatures, foliage, rocks, and soft shapes: sculpt primary forms in Sculpt Mode using a clean base, Multiresolution/remesh as appropriate, working silhouette → primary → secondary → selected fine detail. Preserve a backup and separate sculpt source from game mesh.
- Hard-surface mechanisms, architecture, tools, and vehicles: use deliberate Edit Mode mesh work and suitable modifiers/curves/booleans. Do not force Sculpt Mode for precision shapes; sculpt organic wear only when helpful.
- Retopologize, reduce, or bake detail when the target requires deformation or game budgets. Model for the real Roblox/player camera, not an arbitrary close-up.

## Roblox texture policy and baking

For Roblox game assets, use UV texture maps by default whenever the asset uses surface textures or visual details: this includes stylized color/pattern work and details transferred from a sculpt. A deliberately textureless asset using simple native materials is the exception; state that choice in the brief or handoff. Do not silently omit textures from an asset whose approved look depends on them.

For textured assets, UV unwrap the final game mesh and bake the needed appearance into real image maps. Bake base color for painted/stylized color and pattern detail, and bake high-poly sculpt detail to suitable maps such as tangent-space normal and ambient occlusion when the target workflow supports them. Add other maps only when Roblox's current import/render path supports and needs them. Use a valid active Image Texture bake target for each material and the intended UV map; avoid accidentally baking into a different or stale image.

Check every expected map before export: the file exists, has non-zero dimensions and pixel data, is not accidentally blank or uniformly empty in the used UV areas, is connected to the intended material/channel, and corresponds to the correct UV map. A deliberately uniform map must be documented. Pack all used maps into the `.blend`; export to GLB with images embedded where Blender's exporter and the target importer support it. If embedding is unavailable, include and link the external files. Reopen or inspect the exported GLB/package to confirm its images and material references are present. “Looks textured in Blender” is not evidence that baking or export succeeded.

## Export and verify

Use current official Roblox documentation for import formats and limits. Record dimensions, units, orientation, pivot, mesh and triangle counts, material names, texture maps, and collision intent. Prefer a supported format that carries the needed geometry and textures, such as GLB when appropriate; verify each export rather than assuming it will transfer.

If a Roblox Studio connection is available, import via its current supported workflow and inspect the visible result in Studio. Confirm silhouette, scale, orientation, each expected texture and its appearance, material behavior, collision, placement, and geometry budgets. If textures are missing or altered, diagnose and correct the transfer (including a separately permitted texture import if needed), then inspect again. Never claim textures transferred successfully without this post-import visual check. If Studio is unavailable, report the in-Studio check as not performed. Uploads can be permanent; use only the destination and asset categories approved for this project, explain each upload, avoid duplicates, and do not publish a game or asset without explicit authorization. Tool permission or Toolbox-use approval is not publishing/upload approval.

Preserve the user’s scene by working on copies before destructive remesh, decimation, UV, baking, or export. Hand off the `.blend`, exported model, any external texture maps, reference links, screenshots, and a short honest QA report.
