# Research sources reviewed

Date reviewed: 2026-12-14

## Local Obsidian material

- Consulted an existing Roblox-focused Obsidian vault. Its notes cover 3D assets, Blender-to-Studio modeling and export, environments, materials and PBR, performance budgets, third-party asset review, visual references, and evidence/testing. The vault also contains attributed third-party material; none of its notes or assets are copied into this skill package.
- The skill recommends that future runs locate an available vault and search only the relevant topics rather than duplicate or ingest an entire vault. No Obsidian files were changed while preparing this package.

## Public Obsidian vaults and workflows

- [Roblox-Obsidian-Vault](https://github.com/Filhao2019/Roblox-Obsidian-Vault) — public Roblox reference vault with game design, 3D assets, Blender→Studio, UI, animation, audio, VFX, code, visual references and workflows. Its README identifies the repository license as MIT and separately discusses third-party media/asset rights. Used as a discovery example; no files copied.
- [claude-brain-starter](https://github.com/Taneelkins/claude-brain-starter) — public Roblox/Blender workflow and Obsidian memory starter. The README is Claude Code-specific and lists MCP/bridge dependencies, which supports the skill’s distinction between portable instructions and host-specific tools. No files/scripts copied or run.
- [Adam Does Roblox Vault](https://github.com/adamdoesroblox/adam-does-roblox-vault) — a large Roblox-focused Obsidian vault indexed with maps, UI, systems, AI workflows and asset notes. The public listing reported `NOASSERTION` license at review, so it is reference-only and its contents should not be redistributed.
- [Cobsidian](https://github.com/Totoro-qaq/Cobsidian) — agent-agnostic Obsidian workflow example that searches before creating, previews changes, asks confirmation, writes atomically, and validates. Used only for the general vault-safety concept; its implementation and scripts are not included.
- [Roblox Game Dev Vault template](https://hektars.itch.io/roblox-game-dev-vault-obsidian) — project tracking, bugs, playtests and launch checklist example. Paid template; not copied.

## Blender research outcome

Web discovery did not surface a clearly maintained, dedicated public Blender Obsidian vault with verifiable licensing and broad modeling coverage. The workflow therefore uses the user’s local Roblox vault’s Blender→Studio notes, installed Blender specialist guidance available in the authoring environment, and future runs’ primary Blender/Roblox documentation. The skill explicitly avoids falsely presenting a general Roblox vault as a Blender-specific one.

## Skill format references

- [Agent Skills format / Codex skill structure](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md)
- [Anthropic custom skill upload format](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

These support a portable folder with `SKILL.md` and supporting files; actual tool execution remains host-specific.
