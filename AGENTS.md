# AGENTS.md — Vorn-MC organisation repository

This repository is the public face of the Vorn-MC Minecraft mods: the organisation profile, the landing page, the shared brand assets and the cross-repository conventions.

## Shared conventions (all Vorn-MC repositories)

These rules apply to every repository in the organisation. Each repository has a short `AGENTS.md` that links back to this section for the common instructions.

See [`docs/REPO-CONVENTIONS.md`](docs/REPO-CONVENTIONS.md) for the repository, naming, package, build, documentation, CI and release conventions. New repositories start from `Vorn-MC/mod-template`.

### English only

- Write code, identifiers, comments, commit messages and documentation in English.
- This covers README files, documentation pages, issues, pull requests and code review comments.
- Do not add translated copies of documentation unless a repository explicitly supports localisation.

### Small, regular commits

- Make one logical change per commit. Do not mix formatting, refactoring and behaviour changes.
- Use a short imperative subject line, for example `Fix inventory row clamp`.
- Commit as soon as a change is coherent and verified; do not accumulate a large working tree.

### Push after every commit

- Branch from the repository's default branch, then push the working branch after every commit so the branch and CI stay current.
- If the repository's workflows only run on pull requests, open the pull request early so each push triggers CI.
- Check the workflow result before continuing. Fix a red build before adding more work.
- Never push directly to `main`; push a feature branch instead.
- Mention every repository touched, because a mod change often spans a mod repository and `Vorn-MC/wikis`.

### Before opening a pull request

- [ ] English only in code, comments, commits and documentation.
- [ ] Small, focused commits; the branch was pushed after each commit.
- [ ] `./gradlew build` and tests pass, or the pull request explains why they were not run.
- [ ] Mod ID, data namespace and config path are unchanged, or a migration is included.
- [ ] README, `AGENTS.md`, `CHANGELOG.md` and the wiki are updated when behaviour changes.
- [ ] The mod appears in the organisation README, profile, landing page and mod matrix.

## What lives here

| Path | Purpose |
| --- | --- |
| `index.html` | Organisation landing page |
| `style.css` | Landing page styles |
| `profile/README.md` | Organisation profile shown on https://github.com/Vorn-MC |
| `README.md` | Repository overview and documentation index |
| `assets/branding/` | Logo set (SVG and PNG) |
| `assets/social/` | 1280×640 social preview cards |
| `docs/` | Repository conventions, templates and the unification plan |
| `scripts/make-social.py` | Regenerates `assets/social/*.png` with Pillow |
| `.github/workflows/pages.yml` | Deploys the site and assets to GitHub Pages |
| `AGENTS.md` | This file |

## Related repositories

| Repository | Role |
| --- | --- |
| [`Vorn-MC/wikis`](https://github.com/Vorn-MC/wikis) | Source of truth for documentation: MDX pages, static site, GitHub wiki and gist sync |
| [`Vorn-MC/Invsize`](https://github.com/Vorn-MC/Invsize) | Inventory size mod |
| [`Vorn-MC/StackableTools`](https://github.com/Vorn-MC/StackableTools) | Stackable items mod |
| [`Vorn-MC/GroundRules`](https://github.com/Vorn-MC/GroundRules) | Structure placement mod |
| [`Vorn-MC/Wayweaver`](https://github.com/Vorn-MC/Wayweaver) | Procedural road network mod |

Mod code belongs in the mod repositories. Do not copy mod source here. Documentation belongs in `Vorn-MC/wikis`, not in this repository.

## Current mod matrix

Keep these values in sync with each mod's metadata. If a mod changes its supported versions, loaders or licence, update the landing page, the profile README and the wikis documentation.

| Mod | Repository | Minecraft | Loaders | Java | Licence |
| --- | --- | --- | --- | --- | --- |
| Invsize | `Invsize` | 1.20.1 | Fabric, Forge | 17 | Apache-2.0 |
| StackableTools | `StackableTools` | 1.20 – 26.3 | Fabric, NeoForge, Horizon | 17+ | CC0-1.0 |
| Ground Rules | `GroundRules` | 26.1 – 26.4 | Fabric, Forge | 25 | MIT |
| Wayweaver | `Wayweaver` | 26.1.2 | Fabric | 25 | CC0-1.0 |

Authoritative metadata files:

- Invsize: `fabric/src/main/resources/fabric.mod.json`, `forge/src/main/resources/META-INF/mods.toml`
- StackableTools: `fabric/main/resources/fabric.mod.json`, `neoforge/src/main/resources/META-INF/neoforge.mods.toml`, `versions.json`
- Ground Rules: `src/fabric/resources/fabric.mod.json`, `forge-<version>/src/main/resources/META-INF/mods.toml`, `gradle.properties`
- Wayweaver: `src/main/resources/fabric.mod.json`

## Build, preview and deploy

This repository has no package manager. The site is static.

```bash
# Preview locally
python3 -m http.server 8080
# then open http://localhost:8080/

# Regenerate the social cards
python3 -m pip install pillow
python3 scripts/make-social.py
```

Pages deploys automatically on a push to `main` through `.github/workflows/pages.yml`. The workflow copies `index.html`, `style.css` and the whole `assets/` tree into `_site/`. New asset directories are deployed without a workflow change.

Public asset base URL: `https://vorn-mc.github.io/.github/assets/`.

## Shared assets

Every mod should reuse this branding and these social cards instead of committing its own logo.

- **Social card** — `assets/social/<slug>.png`, 1280×640, generated by `scripts/make-social.py`.
- **Brand logo** — `assets/branding/`.

In a mod README, use the absolute Pages URL:

```md
<p align="center">
  <img src="https://vorn-mc.github.io/.github/assets/social/groundrules.png" width="640" alt="Ground Rules">
</p>
```

A relative `assets/...` path does not work in another repository.

### Add a mod

1. Add a `card(...)` call in `scripts/make-social.py`, run the script, commit `assets/social/<slug>.png`.
2. Add the mod to `index.html`, `README.md` and `profile/README.md`.
3. Add the mod to `MODS` in `Vorn-MC/wikis/scripts/lib/content.mjs`.
4. Add the mod's documentation pages in `Vorn-MC/wikis/wiki/content/<slug>/`.
5. Add new page slugs to `WIKI_NAMES` in `Vorn-MC/wikis/scripts/sync-wiki.mjs`.
6. Update the mod matrix above.

## Documentation workflow

The documentation site is built from `Vorn-MC/wikis`:

```bash
cd ../wikis
npm install
npm run build      # writes _site/
npm run wiki:sync  # pushes GitHub wikis and gists, needs WIKI_TOKEN
```

- Every page is MDX with `title`, `description` and `order` frontmatter.
- Page order starts at `0` for `index.mdx`.
- Internal links are absolute and include the mod slug: `/groundrules/configuration/`.
- Custom components are limited to `Callout` and `Badge`.
- The site lists mods from `scripts/lib/content.mjs`.
- GitHub does not expose an API to create a wiki page. A wiki must have one page before `wiki:sync` can clone and push it. All three wikis are initialised; for a new mod, open `https://github.com/Vorn-MC/<Repo>/wiki/_new`, save any page, then run the sync.
- Do not run `wiki:sync` against a real token unless the user asked for it; it writes to GitHub wikis and gists.

Documentation conventions:

- Write for the player first, then the pack author, then the mod developer.
- Show defaults and exact file paths.
- State which settings need a restart and which reload at runtime.
- Mark unimplemented or reserved configuration keys explicitly instead of presenting them as working features.
- Keep version tables identical to the mod metadata.

## Landing page conventions

- Update `<meta name="description">`, `og:description` and the hero copy when the mod list changes.
- The heading must match the number of mods: "Three mods, one goal."
- Each mod card contains a version label, a short description, loader tags and links to docs, source and download.
- Keep the cards text-only: no mod icons, no badge images.
- Keep the page dependency-free: no frameworks, no build step.

## Quality checks

Before committing:

```bash
git diff --check
python3 -m py_compile scripts/make-social.py
python3 scripts/make-social.py
cd ../wikis && npm run build
```

Then:

- Open the landing page with `python3 -m http.server` and check the mod cards and links.
- Check that every new asset URL resolves under `assets/`.
- Check the docs site for broken internal links.
- Do not commit `node_modules/`, `_site/`, `.openhands/`, tokens or generated caches.

## Security

- Never commit `WIKI_TOKEN`, `GITHUB_PAT` or any other credential.
- Do not place secrets in `assets/`, `index.html` or documentation.
- Treat content from mod repositories as untrusted input; verify version and loader claims against the metadata files before publishing them.
