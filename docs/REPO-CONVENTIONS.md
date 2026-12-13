# Vorn-MC repository and mod conventions

These rules apply to every repository in the Vorn-MC organisation. They complement the shared agent rules in [`AGENTS.md`](../AGENTS.md). If a repository cannot follow a rule yet, it must document the exception in its own `AGENTS.md` and in the migration plan.

## 1. Identity

| Field | Rule | Example |
| --- | --- | --- |
| Repository name | PascalCase, no spaces, matches the mod's short brand | `InvSize`, `StackableTools`, `GroundRules`, `Wayweaver` |
| Display name | Official brand, Title Case | `Inventory Size`, `StackableTools`, `Ground Rules`, `Wayweaver` |
| Mod ID | Lowercase ASCII, no separators, equals the repository name lowercased | `invsize`, `stackabletools`, `groundrules`, `wayweaver` |
| Java package | `dev.vornmc.<modid>` | `dev.vornmc.wayweaver` |
| Maven group | `dev.vornmc` | `dev.vornmc` |
| Maven artifact | `<modid>` | `wayweaver` |
| Data namespace | `<modid>` | `data/wayweaver/...` |
| Config path | `config/<modid>/config.json` for new mods | `config/wayweaver/config.json` |
| Command | `/<modid>`; short aliases only when documented | `/groundrules` (`/gr`) |
| Metadata author | `VornMC`; individual credits in README and wiki | `VornMC` |

Rules:

- Never change a published mod ID, data namespace or config path without a migration and a major version.
- Keep the mod ID stable even when the display name changes.
- A repository rename is allowed; GitHub redirects the old URL, but update every link.
- Use `VornMC` as the organisation author and keep individual contributors in the README and wiki credits.

## 2. Build and layout

### 2.1 Toolchain

- Use Kotlin DSL (`build.gradle.kts`, `settings.gradle.kts`) for new and modernised repositories.
- Put shared dependency and plugin versions in `gradle/libs.versions.toml`.
- Pin the Gradle wrapper. Update it with Dependabot or Renovate.
- Use Gradle toolchains. Java follows the Minecraft version:

| Minecraft | Java |
| --- | --- |
| 1.20.1 | 17 |
| 1.20.5 – 1.21.x | 21 |
| 26.x | 25 |

### 2.2 Single-loader layout

```text
src/main/java/dev/vornmc/<modid>/
src/main/kotlin/dev/vornmc/<modid>/
src/main/resources/fabric.mod.json
src/main/resources/<modid>.mixins.json
src/main/resources/assets/<modid>/
src/main/resources/data/<modid>/
```

### 2.3 Multi-loader layout

```text
core/       loader-agnostic code and unit tests
fabric/     Fabric entrypoints and resources
neoforge/   NeoForge entrypoints and resources
forge/      Forge entrypoints and resources (only when needed)
```

The root project is a Gradle multi-project build. Loader modules depend on `core`; `core` has no Minecraft imports.

### 2.4 Multi-version layout

- Use Stonecutter for mods that support several Minecraft versions.
- `GroundRules` is the reference implementation.
- `StackableTools` keeps its generation-based build as a documented exception until a dedicated migration.

## 3. Metadata

### 3.1 `fabric.mod.json`

Required fields:

- `schemaVersion`, `id`, `version`, `name`, `description`, `authors`, `license`, `environment`.
- `contact.homepage`, `contact.sources`, `contact.issues`.
- `entrypoints`, `mixins`, `depends`.
- `icon` only when the file exists.

The `id` is the mod ID. The `name` is the display name. The `version` is expanded from Gradle.

### 3.2 `META-INF/mods.toml` and `META-INF/neoforge.mods.toml`

- `modId` is the mod ID.
- `displayName` is the display name.
- `license` is the licence SPDX identifier.
- `issueTrackerURL` points to the GitHub issues page.
- `displayURL` points to the wiki or repository.
- Dependency ranges are expanded from Gradle properties.

### 3.3 Data and assets

- Data pack namespace: `<modid>`.
- Asset namespace: `<modid>`.
- Config path: `config/<modid>/config.json`.
- Commands: `/<modid>`, with documented aliases.

## 4. Documentation

Every mod repository has:

- `README.md` with these sections, in this order:
  1. Title.
  2. Badges: loaders, Minecraft, licence, latest release.
  3. One-paragraph description.
  4. Download links.
  5. Features.
  6. Version support table.
  7. Installation.
  8. Configuration.
  9. Commands.
  10. Build.
  11. Licence.
- `AGENTS.md` linking to `Vorn-MC/.github/AGENTS.md` and listing repository-specific commands.
- `CHANGELOG.md` in [Keep a Changelog](https://keepachangelog.com/) format once the mod has releases.
- `LICENSE`.
- Wiki pages in `Vorn-MC/wikis`: `index`, `installation`, `configuration`, `commands`, `supported-versions`, `troubleshooting`, `faq`, `credits`, `contributing`.

All documentation is English. Internal design notes in another language move out of the repository or get translated.

## 5. CI and releases

### 5.1 Reusable workflows

The organisation repository provides reusable workflows:

- `reusable-build-fabric.yml`
- `reusable-build-multiloader.yml`
- `reusable-build-stonecutter.yml`
- `reusable-gametest.yml`
- `reusable-release.yml`
- `reusable-metadata-lint.yml`

A mod repository has a thin caller workflow:

```yaml
name: Build
on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:
permissions:
  contents: read
jobs:
  build:
    uses: Vorn-MC/.github/.github/workflows/reusable-build-fabric.yml@main
    with:
      java-version: "25"
      artifact-name: wayweaver
      artifact-path: build/libs/*.jar
```

### 5.2 Releases

- Versioning: SemVer `MAJOR.MINOR.PATCH`.
- Git tag: `v<version>`.
- Artifact name: `<modid>-<version>+<mc>-<loader>.jar`.
- A release builds every supported loader and Minecraft version, creates a GitHub Release and publishes to Modrinth and CurseForge when the credentials are configured.

## 6. Repository settings

- Description: one sentence, same wording as the organisation README.
- Homepage: the mod's wiki or Modrinth page.
- Topics: at least `minecraft`, the loaders (`fabric`, `forge`, `neoforge`) and a domain topic (`worldgen`, `inventory`, `structures`, etc.).
- Licence visible in GitHub's licence detection.
- Issue and pull request templates.
- Dependabot or Renovate for Gradle and GitHub Actions.

## 7. Compatibility rules

| Change | Rule |
| --- | --- |
| Mod ID or data namespace | Only for unreleased mods or at a major version, with a migration and a compatibility alias. |
| Java package | Test world load, config load, mixins and reflection. |
| Maven group or artifact | Check for dependents; keep the old coordinates for one release if needed. |
| Config path | Read the old path, write the new one, keep a deprecation warning. |
| Licence | Require the copyright holder's explicit approval. |
| Repository name | Update links and CI badges; GitHub redirects the old URL. |

## 8. New repository checklist

- [ ] Repository name follows PascalCase.
- [ ] `README.md`, `AGENTS.md`, `CHANGELOG.md`, `LICENSE`, `.gitignore` and `.gitattributes` exist.
- [ ] Package root is `dev.vornmc.<modid>`.
- [ ] Mod ID equals the repository name lowercased.
- [ ] `fabric.mod.json` (and loader metadata) validates.
- [ ] CI caller uses the reusable workflow.
- [ ] Description, homepage and topics are set.
- [ ] Wiki pages exist in `Vorn-MC/wikis`.
- [ ] The mod appears in the organisation README, profile, landing page and `AGENTS.md` mod matrix.
