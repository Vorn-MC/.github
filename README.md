# Vorn-MC

<p align="center">
  <img src="assets/branding/vorn-mc-logo.svg" alt="Vorn-MC logo" width="140">
</p>

<p align="center">
  <img src="assets/badges/fabric.svg" alt="Fabric">
  <img src="assets/badges/forge.svg" alt="Forge">
  <img src="assets/badges/neoforge.svg" alt="NeoForge">
  <img src="assets/badges/minecraft.svg" alt="Minecraft 26.x">
  <img src="assets/badges/license-mit.svg" alt="MIT">
</p>

<p align="center">
  Open Minecraft mods for Fabric, Forge and NeoForge.<br>
  <a href="https://vorn-mc.github.io/.github/">Website</a> ·
  <a href="https://vorn-mc.github.io/wikis/">Documentation</a>
</p>

## Mods

- [Invsize](https://github.com/Vorn-MC/Invsize) — configurable inventory size for Minecraft 1.20.1 (Fabric, Forge).
- [StackableTools](https://github.com/Vorn-MC/StackableTools) — stackable tools, potions and enchanted books (Fabric, NeoForge, Horizon).
- [Ground Rules](https://github.com/Vorn-MC/GroundRules) — smarter structure placement for Minecraft 26.x (Fabric, Forge).

## Repositories

| Repository | Purpose |
| --- | --- |
| [`Vorn-MC/.github`](https://github.com/Vorn-MC/.github) | Landing page, branding, shared assets and organisation profile |
| [`Vorn-MC/wikis`](https://github.com/Vorn-MC/wikis) | MDX documentation, static site and wiki/gist sync |
| [`Vorn-MC/Invsize`](https://github.com/Vorn-MC/Invsize) | Inventory size mod |
| [`Vorn-MC/StackableTools`](https://github.com/Vorn-MC/StackableTools) | Stackable items mod |
| [`Vorn-MC/GroundRules`](https://github.com/Vorn-MC/GroundRules) | Structure placement mod |

## Documentation

The documentation is written in MDX in [`Vorn-MC/wikis`](https://github.com/Vorn-MC/wikis) and published in three places:

| Output | Where |
| --- | --- |
| Static docs site | https://vorn-mc.github.io/wikis/ |
| StackableTools GitHub wiki | https://github.com/Vorn-MC/StackableTools/wiki |
| Invsize GitHub wiki | https://github.com/Vorn-MC/Invsize/wiki |
| Ground Rules GitHub wiki | https://github.com/Vorn-MC/GroundRules/wiki |

Each mod also has a multi-file gist mirror created by `npm run wiki:sync`:

- Invsize: https://gist.github.com/YoannDev90/be8be4899a88b13d320d4e57a14331d6
- StackableTools: https://gist.github.com/YoannDev90/d0c8c88523c593517c00008affc562ca
- Ground Rules: https://gist.github.com/YoannDev90/364551906a1751e8d326f617a4f93a11

## Shared assets

The `assets/` tree is deployed with the site and reused by every mod repository:

- `assets/branding/` — logo (SVG + PNG 1024/512/128/64) and preview sheet
- `assets/mods/` — one 128×128 SVG icon per mod
- `assets/badges/` — loader, Minecraft, Java, side and licence badges
- `assets/social/` — 1280×640 social preview cards
- `scripts/make-social.py` — regenerates the social cards with Pillow

Public asset base URL: `https://vorn-mc.github.io/.github/assets/`. See [`assets/README.md`](assets/README.md) for the full list and usage examples.

## Repository layout

- `index.html`, `style.css` — landing page
- `assets/` — branding, mod icons, badges and social previews
- `profile/README.md` — organisation profile
- `.github/workflows/pages.yml` — deploys the landing page and assets
- `AGENTS.md` — repository conventions, mod matrix and documentation workflow

## License

MIT for the site and branding. Each mod keeps its own licence:

| Mod | Licence |
| --- | --- |
| Invsize | Apache-2.0 |
| StackableTools | CC0-1.0 |
| Ground Rules | MIT |
