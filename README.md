# Website project

Premium AI website: plain static HTML/CSS/JS with a Three.js 3D hero, built with the
Scrollcraft skill (`.claude/skills/scroll-craft/SKILL.md`).

- `site/`: the website (what gets deployed)
- `deploy/`: hand-off notes and hosting configs for IT
- `scripts/export.sh [name]`: makes `dist/<name>.zip`, website only, **no Git history**
- Preview locally: `node .claude/skills/scroll-craft/scripts/serve.mjs --root site --port 4500`

Status: skeleton ready, waiting for the project brief.
