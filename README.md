# Roblox Studio and Blender Skills

GitHub: https://github.com/Philipp460/roblox-studio-and-blender-skills

Portable, AI-agent-oriented `SKILL.md` instructions for Roblox game/world building and Blender asset modeling. The skills describe workflows; they do not supply MCP tools or make them universal. A host must provide and authorize any Blender/Roblox connections, browser/search, image inspection, and file access needed for a specific task.

## Included skills

- `skills/roblox-studio-worker/` — project interview, vault/reference research, Roblox map workflow, third-party Toolbox intake, and evidence-based validation. Includes focused reference files.
- `skills/blender-sculpt-worker/` — standalone Blender asset workflow with references, sculpting for organic forms, mesh/modifier modeling for hard-surface forms, baked textures, screenshots, and Roblox export verification.
- `dist/*.zip` — one complete skill folder per archive. Whether a host accepts Agent Skills folders or ZIP imports depends on that host's own installation flow.

## Install

- **Agent Skills-compatible tools:** copy a skill folder into the tool’s skill directory and restart/reload skills if required. The exact location and loading behavior vary by product.
- **ZIP imports:** use a ZIP only if the AI host documents support for importing Agent Skills ZIPs; follow that product’s upload steps.
- **Other agents:** adapt the folder only if they support the `SKILL.md` Agent Skills format. The included instructions do not install MCP servers or grant permissions.

For the complete workflow, enable both skills. The game builder includes the Roblox workflow and links to the standalone Blender guidance; the Blender skill can also be used independently.

## Design choices and limits

- The Markdown instructions are model-neutral; MCP tool names, permissions, and integrations are not. Skills require the host to discover current tool capabilities and use only available tools.
- The setup interview is intentionally detailed but grouped; the user may answer “choose sensible defaults.”
- References are mandatory for custom visual work. Use supplied references or research/open a suitable online reference, cite it, and adapt general traits rather than copying protected content.
- “Sculpt everything” is not a good universal 3D rule. Organic assets use Sculpt Mode; hard-surface models use intentional Edit Mode geometry and modifiers. Finished assets must not be primitive piles; temporary blockouts are allowed.
- Toolbox permission is scoped to the current project and explicit asset categories. Every asset still gets provenance, rights, hierarchy, and script review before insertion.
- Run `python3 scripts/check_skill_packages.py --build` to rebuild both ZIPs from the skill folders and check required `name`/`description` metadata, referenced local files, and exact ZIP paths and file contents. The check uses only the Python 3 standard library; it does not validate all YAML syntax or test host behavior.
- The check does not exercise skill behavior in an AI host. Claude, Blender, and Roblox Studio behavior has not been live-tested; no isolated Blender scene or Roblox test place was provided for this review.

## License

MIT. Keep the copyright and license notice with copies or substantial portions. See [`LICENSE`](LICENSE).

## Research basis

See `research-sources.md` for the local Roblox vault review and public vault/workflow sources. External sources and vaults are reference material, not copied into these skills.
