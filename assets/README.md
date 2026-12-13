# Shared Vorn-MC assets

Assets in this directory are deployed with the organisation site and reused by every mod repository and by the documentation site.

Public base URL: `https://vorn-mc.github.io/.github/assets/`

Raw fallback: `https://raw.githubusercontent.com/Vorn-MC/.github/main/assets/`

## Contents

| Path | Format | Size | Use |
| --- | --- | --- | --- |
| `branding/vorn-mc-logo.svg` | SVG | vector | Organisation logo, docs header, favicon |
| `branding/vorn-mc-logo-1024.png` | PNG | 1024×1024 | Social previews, store listings |
| `branding/vorn-mc-logo-512.png` | PNG | 512×512 | Avatars, icons |
| `branding/vorn-mc-logo-128.png` | PNG | 128×128 | Apple touch icon, small avatars |
| `branding/vorn-mc-logo-64.png` | PNG | 64×64 | Inline icons |
| `branding/preview.png` | PNG | preview sheet | Branding overview |
| `mods/invsize.svg` | SVG | 128×128 | Invsize icon |
| `mods/stackabletools.svg` | SVG | 128×128 | StackableTools icon |
| `mods/groundrules.svg` | SVG | 128×128 | Ground Rules icon |
| `badges/*.svg` | SVG | 28 px high | Loader, Minecraft, Java, side and licence badges |
| `social/vorn-mc.png` | PNG | 1280×640 | Organisation social preview |
| `social/invsize.png` | PNG | 1280×640 | Invsize social preview |
| `social/stackabletools.png` | PNG | 1280×640 | StackableTools social preview |
| `social/groundrules.png` | PNG | 1280×640 | Ground Rules social preview |

## Badges

| Badge | File |
| --- | --- |
| Fabric | `badges/fabric.svg` |
| Forge | `badges/forge.svg` |
| NeoForge | `badges/neoforge.svg` |
| Horizon | `badges/horizon.svg` |
| Minecraft 26.x | `badges/minecraft.svg` |
| Java 25 | `badges/java.svg` |
| Server-side | `badges/server-side.svg` |
| MIT | `badges/license-mit.svg` |
| Apache 2.0 | `badges/license-apache-2.0.svg` |
| CC0 1.0 | `badges/license-cc0.svg` |

## Use in a mod README

```md
<p>
  <img src="https://vorn-mc.github.io/.github/assets/mods/groundrules.svg" width="96" alt="Ground Rules">
</p>

![Fabric](https://vorn-mc.github.io/.github/assets/badges/fabric.svg)
![Forge](https://vorn-mc.github.io/.github/assets/badges/forge.svg)
![Minecraft 26.x](https://vorn-mc.github.io/.github/assets/badges/minecraft.svg)
![MIT](https://vorn-mc.github.io/.github/assets/badges/license-mit.svg)
```

Use the absolute Pages URL, not a relative path: a mod repository cannot resolve `assets/` from this repository.

## Use in the landing page

The landing page references the assets locally:

```html
<img src="assets/mods/groundrules.svg" alt="" width="26" height="26">
```

## Style rules

- Background `#0B0E12`, panel `#121820`, line `#26303C`.
- Text `#E8EEF5`, muted `#9BA8B6`.
- Accent `#6FE05E`, light accent `#C9FF80`, dark accent `#1E9955`.
- Mod icons are square SVG files with a 28 px corner radius at 128 px.
- Social previews are 1280×640 PNG files with the logo, the mod name, one tagline and loader chips.

## Add a mod

1. Add `assets/mods/<slug>.svg` (128×128, same palette and corner radius).
2. Add `assets/social/<slug>.png` (1280×640) with `scripts/make-social.py`.
3. Add the mod to `index.html`, `README.md` and `profile/README.md`.
4. Add the mod to `MODS` in `Vorn-MC/wikis/scripts/lib/content.mjs` and its pages to the documentation.
5. Add the mod's loader, Minecraft and licence badges to the mod README.

## Regenerate the social cards

```bash
python3 -m pip install pillow
python3 scripts/make-social.py
```

The script reads `assets/branding/vorn-mc-logo-1024.png` and writes the four cards in `assets/social/`. Edit the `card(...)` calls at the bottom to change a title, tagline or chip list.
