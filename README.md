# Roblox Studio and Blender Skills

GitHub: https://github.com/Philipp460/roblox-studio-and-blender-skills

Status: first portable draft completed on 2026-12-14.

Portable, AI-agent-oriented `SKILL.md` instructions for Roblox game/world building and Blender asset modeling. The package is designed for platforms that support the Agent Skills format; it does not make MCP tools universal. A host must still provide Blender/Roblox connections, browser, and file access for direct execution.

## Included skills

- `skills/roblox-studio-worker/` — project interview, vault/reference research, Roblox map workflow, third-party Toolbox intake, and evidence-based validation. Includes focused reference files.
- `skills/blender-sculpt-worker/` — standalone Blender asset workflow with references, sculpting for organic forms, mesh/modifier modeling for hard-surface forms, baked textures, screenshots, and Roblox export verification.
- `dist/*.zip` — Claude-ready skill folders (one skill per archive) and usable as import packages on other compatible hosts.

## Install

- **Codex/Agent Skills-compatible tools:** copy a skill folder into the tool’s skill directory (for Codex, `~/.codex/skills/<skill-name>/`) and restart/reload skills if required.
- **Claude custom skills:** upload the matching ZIP from `dist/` in Customize → Skills.
- **Other agents:** use the folder if they support the `SKILL.md` Agent Skills format; attach/enable it using that product’s instructions.

For the complete workflow, enable both skills. The game builder includes the Roblox workflow and links to the standalone Blender guidance; the Blender skill can also be used independently.

## Design choices and limits

- The Markdown instructions are model-neutral; MCP tool names, permissions, and integrations are not. Skills require the host to discover current tool capabilities and use only available tools.
- The setup interview is intentionally detailed but grouped; the user may answer “choose sensible defaults.”
- References are mandatory for custom visual work. Use supplied references or research/open a suitable online reference, cite it, and adapt general traits rather than copying protected content.
- “Sculpt everything” is not a good universal 3D rule. Organic assets use Sculpt Mode; hard-surface models use intentional Edit Mode geometry and modifiers. Finished assets must not be primitive piles; temporary blockouts are allowed.
- Toolbox permission is scoped to the current project and explicit asset categories. Every asset still gets provenance, rights, hierarchy, and script review before insertion.
- The skill folders pass the local SKILL.md structure validator and are packaged. Their behavior has not been tested inside Claude or another host, and no Roblox place or Blender scene was modified as part of this authoring task.

## License

MIT. Keep the copyright and license notice with copies or substantial portions. See [`LICENSE`](LICENSE).

## Research basis

See `research-sources.md` for the local Roblox vault review and public vault/workflow sources. External sources and vaults are reference material, not copied into these skills.
