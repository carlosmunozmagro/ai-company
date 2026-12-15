# Website project

Premium AI website: plain static HTML/CSS/JS with a Three.js 3D hero, built with the
Scrollcraft skill (`.claude/skills/scroll-craft/SKILL.md`).

- `site/`: the website (what gets deployed)
- `deploy/`: hand-off notes and hosting configs for IT
- `scripts/export.sh [name]`: makes `dist/<name>.zip`, website only, **no Git history**
- Preview locally: `node .claude/skills/scroll-craft/scripts/serve.mjs --root site --port 4500`

Project: MADRID TERRITORIO WAIQ by PONS (LAB PONS, Entidad de Enlace, Comunidad de Madrid).
Sources: memoria técnica v6, deck v3-3 and the earlier HTML draft (logo and funding logos kept).

- `site/js/hero3d.js`: the 3D stage (logo orbits split into Web3 / IA / Cuántica and rejoin)
- `site/js/site.js`: technology focus control, diagnostic, agenda, articles, form
- Preview on GitHub Pages: `.github/workflows/pages.yml` (Settings > Pages > Source: GitHub Actions)
