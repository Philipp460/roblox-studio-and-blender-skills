# Roblox world and third-party assets

## World design

Before placing geometry, define the player's traversal, camera, map scale, first-view composition, landmarks, routes, gameplay zones, spatial variety, and transition between areas. If the project already exists, inspect its world and scripts that refer to map names, tags, attributes, or object paths. Preserve those dependencies or update and test them deliberately.

Build macro structure and playable routes first, then supporting structures, then selective details. Every region should have a distinct spatial identity, not only a palette change. Design from actual spawn/player views and test routes in Play mode. Capture screenshots at spawn, play distance, and close range when useful. Keep performance, streaming, collisions, mobile readability, and recovery from falls in mind.

Temporary blockout parts are fine. Do not present primitive-only blockout as a finished map. Avoid grid-like prop scattering. Use Roblox Terrain and native parts for suitable simple structures, authored mesh assets for complex/organic landmarks, and Blender MCP when it is available and materially improves the result. For mesh import, consult the current Roblox import procedure and documentation. Verify imported scale, orientation, textures, materials, collision, and placement in Studio.

## Toolbox/Creator Store intake

Get project-specific user permission before selecting/inserting Toolbox assets. If the user grants project-wide permission, limit it to the agreed categories and show the proposed asset list before adding items. For each item record source, creator, asset ID, terms, purpose, and whether it contains scripts.

Inspect the full hierarchy and source of every script before enabling it. Keep third-party scripts disabled/quarantined during inspection. Search for obfuscation, remote calls, dynamic `require`, HTTP/network calls, unexpected DataStore access, hidden models, unrelated functionality, and name/path collisions. Do not run suspicious scripts to see what they do. Prefer script-free decorative models; write required behavior as new reviewed project code. Reject items with unclear rights, hidden behavior, or unreviewable code. Re-check the current Creator Store terms and Roblox docs where relevant.

Using the Toolbox is optional: create original UI, decor, and models when a safe/relevant asset is not available. Never upload, publish, spend, or change account/game settings based only on generic tool permission.

## Evidence

After each meaningful Studio pass, verify the expected objects in the hierarchy and inspect a screenshot or playtest. When importing from Blender, record and check the source dimensions, orientation, triangle count, map/material expectations, texture maps, and an asymmetric orientation landmark. Report built, tested, and unverified items separately.
