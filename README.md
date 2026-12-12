# Vorn-MC

<p align="center">
  <img src="assets/branding/vorn-mc-logo.svg" alt="Vorn-MC logo" width="140">
</p>

<p align="center">
  Open Minecraft mods for Fabric, Forge and NeoForge.<br>
  <a href="https://vorn-mc.github.io/.github/">Website</a> ·
  <a href="https://vorn-mc.github.io/.github/wiki/">Documentation</a>
</p>

## Mods

- [Invsize](https://github.com/Vorn-MC/Invsize) — configurable inventory size for Minecraft 1.20.1.
- [StackableTools](https://github.com/Vorn-MC/StackableTools) — stackable tools, potions and enchanted books.

## Documentation

The documentation is written in MDX under [`wiki/content/`](wiki/content/) and published in three places:

| Output | Where |
| --- | --- |
| Static docs site | https://vorn-mc.github.io/.github/wiki/ |
| Invsize GitHub wiki | Prepared, blocked while `Vorn-MC/Invsize` is private |
| StackableTools GitHub wiki | https://github.com/Vorn-MC/StackableTools/wiki |

Each mod also has a multi-file gist mirror:

- Invsize: https://gist.github.com/YoannDev90/be8be4899a88b13d320d4e57a14331d6
- StackableTools: https://gist.github.com/YoannDev90/d0c8c88523c593517c00008affc562ca

The MDX build renders the site with syntax highlighting, a per-mod sidebar and prev/next navigation. `scripts/sync-wiki.mjs` converts the same MDX to GitHub-flavoured Markdown, pushes it to each mod's wiki git repository and updates the gist mirror.

## Repository layout

- `index.html`, `style.css` — landing page
- `assets/branding/` — logo (SVG + PNG 1024/512/128/64) and preview sheet
- `wiki/content/` — MDX documentation, one directory per mod
- `wiki/wiki.css` — docs site stylesheet
- `scripts/build-wiki.mjs` — static site build
- `scripts/sync-wiki.mjs` — GitHub wiki and gist sync
- `.github/workflows/pages.yml` — build and deploy to GitHub Pages

## Local development

```bash
npm install
npm run build      # writes _site/
npm run wiki:sync  # pushes wikis and updates gists (needs a token)
```

`wiki:sync` reads `WIKI_TOKEN` (or `GITHUB_PAT`), which must have `repo` and `gist` scopes. GitHub does not expose an API to create wiki pages, so each wiki must contain one page before the first sync.

GitHub Free only enables wikis on public repositories. StackableTools is public, so its wiki is live. Invsize is private; its documentation is available on the site and in the gist, and its wiki will sync once the repository is public or the organisation moves to GitHub Team.

## License

MIT for the site and branding. Each mod keeps its own licence.
