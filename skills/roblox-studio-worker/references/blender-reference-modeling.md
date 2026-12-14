# Blender reference modeling for game assets

Use this workflow for Blender assets created through Blender MCP or another available Blender integration. Read current Blender/Roblox skill guidance if the host offers it. Do not assume a particular MCP tool name: discover available operations and call only tools that actually exist.

## References and visual checkpoints

1. Use a user-supplied image/brief when available. Otherwise, search online for reference imagery, open and inspect the source, and keep a source link plus a short visual analysis. If no suitable usable reference can be found, tell the user and ask for one or propose a clearly marked original design.
2. Before modeling, record the target use, Roblox scale, camera distance, style, silhouette, key proportions, material cues, texture budget, and any features that must remain readable. Separate visible evidence from assumptions.
3. Capture a baseline screenshot of the current Blender scene. Match silhouette and camera before fine detail. After primary forms, detail, materials/texture, and export setup, capture a screenshot and compare it with the reference; fix the biggest visible mismatch before continuing.

## Model with intent, not primitive piles

- Do not make a finished asset by merely arranging cubes, spheres, or other default primitives. Temporary primitives may be used for a quick blockout or scale guide, then replace them with authored, connected or intentionally modular geometry.
- For organic characters, creatures, rocks, foliage clusters, and soft forms, sculpt the primary shape in Sculpt Mode using an appropriate base mesh, Multiresolution or remesh workflow. Work silhouette → primary forms → secondary forms → selected small details. Keep a clean backup and separate high-poly sculpt from the game mesh.
- For mechanical, architectural, and hard-surface assets, use deliberate Edit Mode topology and suitable modifiers/curves/booleans. Do not force Sculpt Mode where it would damage precision or topology. Sculpting may add organic wear or damage where useful.
- Build large forms before details. Keep geometry, silhouette, and detail density appropriate to Roblox viewing distance and current technical limits. Retopologize or reduce geometry where deformation, import limits, or performance require it.
- Ask many design questions during the initial brief, but batch them; do not interrupt every modeling operation with a new questionnaire. Confirm the important design direction and tool/asset permissions before expensive generation, permanent uploads, or destructive scene changes.

## UVs, baked textures, and Roblox export

- Use a UV map and bake visual surface detail into texture images when a textured game asset is requested or needed. A high-poly sculpt should transfer detail to a clean low-poly mesh through appropriate maps such as base color, normal and ambient occlusion; add other maps only when the target renderer uses them.
- Pack texture images into the Blender project and embed them in GLB when supported. Keep source images and the `.blend` intact; do not discard high-poly or bake sources until the result is checked.
- Do not claim texture maps are “baked” merely because a material looks textured in Blender. Verify that bake files exist, are non-empty, assigned to the correct material, and included in the exported asset.
- Export a Roblox-suitable GLB/FBX according to the current Roblox import documentation and applicable import skill. Record dimensions, units, orientation, pivot, mesh count, polygon count, material names, texture maps, and collision intent. Keep the final game model within current platform budgets; look up limits instead of hardcoding remembered values.
- After importing, inspect the asset in Roblox Studio. Confirm silhouette, scale, axis/orientation, texture presence and visual appearance, material behavior, collision, and anchoring/placement. Repair the source and re-import only when needed; avoid duplicate permanent uploads.

## Checkpoints and handoff

Keep project objects/collections named and organized. Preserve the user’s open scene; work on copies for destructive remesh, decimation, UV, bake, or export steps. After each substantial stage, report what changed and show a screenshot if the tool supports it. The handoff should include source `.blend`, exported file, texture files (if not embedded), reference URLs, a short QA report, and anything not verified.
