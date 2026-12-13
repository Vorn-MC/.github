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
| `social/vorn-mc.png` | PNG | 1280×640 | Organisation social preview |
| `social/invsize.png` | PNG | 1280×640 | Invsize social preview |
| `social/stackabletools.png` | PNG | 1280×640 | StackableTools social preview |
| `social/groundrules.png` | PNG | 1280×640 | Ground Rules social preview |

## Use in a mod README

```md
<p align="center">
  <img src="https://vorn-mc.github.io/.github/assets/social/groundrules.png" width="640" alt="Ground Rules">
</p>
```

Use the absolute Pages URL, not a relative path: a mod repository cannot resolve `assets/` from this repository.

## Style rules

- Background `#0B0E12`, panel `#121820`, line `#26303C`.
- Text `#E8EEF5`, muted `#9BA8B6`.
- Accent `#6FE05E`, light accent `#C9FF80`, dark accent `#1E9955`.
- Social previews are 1280×640 PNG files with the logo, the mod name, one tagline and loader chips.
- Do not add standalone mod icons or badge images; the landing page and READMEs use text and tags.

## Add a mod

1. Add a `card(...)` call in `scripts/make-social.py`, run the script, commit `assets/social/<slug>.png`.
2. Add the mod to `index.html`, `README.md` and `profile/README.md`.
3. Add the mod to `MODS` in `Vorn-MC/wikis/scripts/lib/content.mjs` and its pages to the documentation.
4. Update the mod matrix in `AGENTS.md`.

## Regenerate the social cards

```bash
python3 -m pip install pillow
python3 scripts/make-social.py
```

The script reads `assets/branding/vorn-mc-logo-1024.png` and writes the four cards in `assets/social/`. Edit the `card(...)` calls at the bottom to change a title, tagline or chip list.
