# Vorn-MC Repository and Mod Conventions Unification Plan

> **For agentic workers:** this is a proposal. Do not start the migrations until the decisions in section 6 are approved. Use the phases in section 4 as the execution order.
>
> **Status:** proposal for review.
> **Date:** 2026-12-13.
> **Scope:** every repository in the Vorn-MC organisation.
> **Goal:** one predictable shape for every mod repository — name, mod ID, package, build, documentation, CI and release — without breaking published mods.
> **Architecture:** define the conventions once in `Vorn-MC/.github`, provide a template repository and reusable workflows, then migrate repositories in risk order: documentation and metadata first, unreleased mods next, published mods last.
> **Tech Stack:** Gradle (Kotlin DSL, version catalogs), Fabric Loom, NeoForge ModDevGradle, ForgeGradle, Stonecutter, GitHub Actions, MDX wikis.
> **Spec:** this document. There is no separate design document.

## Global constraints

- Never change a published mod ID, data namespace or config path without a migration and a major version.
- Never relicense a mod without the copyright holder's explicit approval.
- English only in code, comments, commit messages and documentation.
- Keep `main` protected by the branch-and-pull-request workflow described in `AGENTS.md`.
- Preserve existing worlds, configs, datapacks and mod compatibility.

## Review focus

- A mod ID or namespace change silently resets configs or breaks worlds.
- A package rename breaks mixin configs, reflection or serialised class names.
- A config path change loses player settings without a migration.
- A build migration changes artifact names or loader metadata and breaks downloads.
- A CI centralisation change leaves one repository without a required check.

---

## 1. Why this plan

The four mod repositories grew independently. Each one uses a different package root, build layout, CI level and release process. That makes onboarding, code sharing and releases slower, and it creates avoidable drift: `Wayweaver` still uses the `roads` mod ID, `StackableTools` metadata still links to `YoannDev90`, two mods have no CI, and the org pages list only three mods.

This plan defines the target conventions, then migrates the repositories in phases ordered by risk. It deliberately does not change published mod IDs or licences without an explicit decision.

## 2. Current state

| Repo | Display name | Mod ID | Java package | Maven group | Build | Loaders | Minecraft | Java | Licence | CI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Invsize` | Inventory Size | `invsize` | `dev.invsize` | `dev.invsize` | 3 separate Groovy builds (`common`, `fabric`, `forge`) | Fabric, Forge | 1.20.1 | 17 | Apache-2.0 | build |
| `StackableTools` | StackableTools | `stackabletools` | `stackabletools` | `stackabletools` | Kotlin DSL multi-project + generation source sets | Fabric, NeoForge, Horizon | 1.20 – 26.3 | 17–25 | CC0-1.0 | build, gametest, generation, release, publish |
| `GroundRules` | Ground Rules | `groundrules` | `dev.vornmc.groundrules` | `dev.vornmc.groundrules` | Kotlin DSL + Stonecutter | Fabric, Forge | 26.1 – 26.4 | 25 | MIT | none |
| `Wayweaver` | Wayweaver | `roads` | `dev.vorn.roads` | `dev.vorn` | Groovy single-project | Fabric | 26.1.2 | 25 | CC0-1.0 | none |

Supporting repositories:

| Repo | Role | Notes |
| --- | --- | --- |
| `.github` | Org profile, landing page, branding, conventions | Mod matrix lists three mods; Wayweaver missing |
| `wikis` | MDX docs site and wiki/gist sync | Pages for Invsize, StackableTools and Ground Rules; Wayweaver missing |

### Observed inconsistencies

1. Four package roots: `dev.invsize`, `stackabletools`, `dev.vornmc.groundrules`, `dev.vorn.roads`.
2. Three Maven group styles: `dev.invsize`, `stackabletools`, `dev.vornmc.groundrules` / `dev.vorn`.
3. Repo and mod identity drift: `Wayweaver` uses mod ID `roads`; `Invsize` uses `invsize` while the display name is `Inventory Size`.
4. Four build shapes: separate Groovy builds, a custom multi-project Kotlin build, Stonecutter, and a single-project Groovy build.
5. Three licence families: Apache-2.0, CC0-1.0 and MIT.
6. Uneven CI: five workflows in StackableTools, one in Invsize, none in GroundRules or Wayweaver.
7. Stale links: StackableTools metadata still points to `YoannDev90/StackableTools`; the org README gist links use `YoannDev90`.
8. Sparse repository metadata: no description, homepage or topics on several repositories; GitHub's licence API reports no detected licence for these repositories.
9. Documentation drift: README styles differ; `GroundRules/PLAN.md` is in French while the organisation rule is English only; Wayweaver has no wiki pages.
10. Versioning drift: `0.1.0`, `1.0.8`, `0.1.0+26.4-forge` and `1.0.0`.

## 3. Target conventions

### 3.1 Identity

| Field | Rule | Examples |
| --- | --- | --- |
| Repository name | PascalCase, no spaces, matches the mod's short brand | `InvSize`, `StackableTools`, `GroundRules`, `Wayweaver` |
| Display name | Official brand, Title Case | `Inventory Size`, `StackableTools`, `Ground Rules`, `Wayweaver` |
| Mod ID | Lowercase ASCII, no separators, equals the repository name lowercased | `invsize`, `stackabletools`, `groundrules`, `wayweaver` |
| Java package | `dev.vornmc.<modid>` | `dev.vornmc.invsize`, `dev.vornmc.stackabletools`, `dev.vornmc.groundrules`, `dev.vornmc.wayweaver` |
| Maven group | `dev.vornmc` | `dev.vornmc` |
| Maven artifact | `<modid>` | `invsize`, `stackabletools`, `groundrules`, `wayweaver` |
| Data namespace | `<modid>` | `data/<modid>/...` |
| Config path | `config/<modid>/config.json` for new mods | `config/wayweaver/config.json` |
| Command | `/<modid>`; short aliases only when documented | `/groundrules` (`/gr`), `/invsize` |
| Author | `VornMC` in metadata; individual credits in README and wiki | `VornMC` |

Notes:

- `Wayweaver` currently uses `roads`. The target is `wayweaver`; section 6 asks whether to migrate now or keep `roads` for compatibility.
- `Invsize` should be renamed to `InvSize` to follow PascalCase. GitHub redirects the old URL.
- Existing config paths stay readable through a migration shim. Do not break existing worlds.

### 3.2 Build and layout

- Use Kotlin DSL (`build.gradle.kts`, `settings.gradle.kts`) for new and modernised repositories.
- Put shared versions in `gradle/libs.versions.toml`.
- Single-loader mods use the standard Gradle layout:

  ```text
  src/main/java/dev/vornmc/<modid>/
  src/main/kotlin/dev/vornmc/<modid>/
  src/main/resources/fabric.mod.json
  src/main/resources/<modid>.mixins.json
  src/main/resources/assets/<modid>/
  src/main/resources/data/<modid>/
  ```

- Multi-loader mods use a root multi-project:

  ```text
  core/       loader-agnostic code and unit tests
  fabric/     Fabric entrypoints and resources
  neoforge/   NeoForge entrypoints and resources
  forge/      Forge entrypoints and resources (only when needed)
  ```

- Multi-version mods use Stonecutter. `GroundRules` is the reference. `StackableTools` keeps its generation-based build as a documented exception until a dedicated migration.
- Java toolchain follows the Minecraft version: 17 for 1.20.1, 21 for 1.20.5–1.21.x, 25 for 26.x. Pin it with Gradle toolchains.
- Pin the Gradle wrapper and update it with Dependabot or Renovate.

### 3.3 Documentation

Every mod repository has:

- `README.md` with the same sections: title, badges (loaders, Minecraft, licence, release), one-paragraph description, download links, features, version support, installation, configuration, commands, build and licence.
- `AGENTS.md` pointing to `Vorn-MC/.github/AGENTS.md` and listing repository-specific commands.
- `CHANGELOG.md` in Keep a Changelog format once the mod has releases.
- `LICENSE`.
- Wiki pages in `Vorn-MC/wikis` using the existing page set: `index`, `installation`, `configuration`, `commands`, `supported-versions`, `troubleshooting`, `faq`, `credits` and `contributing`.

All documentation is English. Internal design notes in another language move out of the repository or get translated.

### 3.4 CI and releases

- Put reusable workflows in `Vorn-MC/.github/.github/workflows/`:
  - `build-fabric.yml` (`workflow_call`)
  - `build-multiloader.yml`
  - `build-stonecutter.yml`
  - `gametest.yml`
  - `release.yml`
- Each mod repository has a thin workflow that calls the reusable one on `push` to `main`, `pull_request` and `workflow_dispatch`.
- Releases run on `v*` tags: build every artifact, create a GitHub Release, publish to Modrinth and CurseForge.
- Versioning: SemVer `MAJOR.MINOR.PATCH`. Multi-version artifacts use `<modid>-<version>+<mc>-<loader>.jar`; the git tag is `v<version>`.

### 3.5 Repository settings

- Description: one sentence, same wording as the org README.
- Homepage: the mod's wiki or Modrinth page.
- Topics: at least `minecraft`, the loaders (`fabric`, `forge`, `neoforge`) and a domain topic (`worldgen`, `inventory`, `structures`, etc.).
- Licence visible in GitHub's licence detection.
- Issue and pull request templates.
- Dependabot or Renovate for Gradle and GitHub Actions.

## 4. Migration phases

### Phase 0 — Approve the conventions

- [ ] Confirm the decisions in section 6.
- [ ] Freeze new repositories until the template exists.
- [ ] Record the approved decisions in this document.

**Exit criteria:** the owner has approved the namespace, naming, licence policy, build standard and the Wayweaver mod ID decision.

### Phase 1 — Central conventions, templates and reusable CI

Files:

- `AGENTS.md` — add a link to `docs/REPO-CONVENTIONS.md` and a pull request checklist.
- `docs/REPO-CONVENTIONS.md` — canonical rules from section 3.
- `docs/templates/README.md`, `docs/templates/AGENTS.md`, `docs/templates/CHANGELOG.md`.
- `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md`.
- `.github/dependabot.yml`.
- `.github/workflows/reusable-build-fabric.yml`, `reusable-build-multiloader.yml`, `reusable-build-stonecutter.yml`, `reusable-gametest.yml`, `reusable-release.yml`.
- New repository `Vorn-MC/mod-template` with the standard Fabric layout, Kotlin DSL, version catalog, CI caller, README/AGENTS/CHANGELOG and a licence placeholder.

Verification:

- Create a throwaway repository from `mod-template`, push it, and confirm the reusable build passes.
- Run the reusable workflow from one existing repository on a test branch.

### Phase 2 — Low-risk normalisation

- [ ] Set description, homepage and topics on `Invsize`, `GroundRules` and `Wayweaver`.
- [ ] Decide whether to keep the maintainer-owned gists (documented as an exception) or replace them with the wikis site, then update the org README links.
- [ ] Replace `YoannDev90` repository links with `Vorn-MC` in StackableTools metadata.
- [ ] Use `VornMC` as the metadata author, keeping individual credits in README and wiki after confirming authorship.
- [ ] Add `CHANGELOG.md` where missing.
- [ ] Add CI callers to `GroundRules` and `Wayweaver`.
- [ ] Add Wayweaver to the org README, profile README, `index.html`, the `AGENTS.md` mod matrix and the `wikis` `MODS` list.
- [ ] Translate or move `GroundRules/PLAN.md`.
- [ ] Normalise README sections while preserving existing content.
- [ ] Rename `Invsize` to `InvSize` (GitHub redirects).

Verification:

- `gh repo view` shows description, homepage and topics.
- `grep -R "YoannDev90"` returns no repository links; personal credits are allowed.
- CI is green for GroundRules and Wayweaver.
- The wikis site builds with the new Wayweaver pages.

### Phase 3 — Wayweaver

Wayweaver is unreleased and early, so it is the best candidate for a full migration.

- [ ] Decide the mod ID: `wayweaver` (recommended) or keep `roads`.
- [ ] Move the package to `dev.vornmc.wayweaver`.
- [ ] Set the Maven group to `dev.vornmc`, artifact `wayweaver`.
- [ ] Convert the Groovy build to Kotlin DSL with a version catalog.
- [ ] Rename `data/roads` to `data/wayweaver` if the mod ID changes.
- [ ] Add the missing icon and fix `fabric.mod.json`.
- [ ] Add the standard CI caller.
- [ ] Add the wiki pages.

Verification:

- `./gradlew build` passes.
- `grep -R "dev.vorn.roads"` returns nothing.
- `fabric.mod.json` validates and the icon exists.
- CI is green.

### Phase 4 — GroundRules

- [ ] Set the Maven group to `dev.vornmc` (artifact `groundrules`), if the mod is not published yet; otherwise keep the existing group and document the exception.
- [ ] Add the Stonecutter reusable CI caller.
- [ ] Add `CHANGELOG.md`, README badges and licence metadata.
- [ ] Keep Stonecutter as the multi-version reference.

Verification:

- Fabric and Forge builds pass for every supported version.
- The CI matrix is green.
- The wiki links and supported-versions page match `stonecutter.properties.toml`.

### Phase 5 — Invsize

- [ ] Move the package to `dev.vornmc.invsize`.
- [ ] Set the Maven group to `dev.vornmc`.
- [ ] Add a config migration from `config/inventorysize.json` to `config/invsize/config.json`, or keep the old path and document the exception.
- [ ] Consolidate the three separate Gradle builds into a root multi-project, or document the exception.
- [ ] Add the release workflow.

Verification:

- Fabric and Forge builds pass.
- Core tests pass.
- A test world with the old config path loads without losing settings.
- CI is green.

### Phase 6 — StackableTools

This is the highest-risk migration because the mod is published, supports many versions and has a custom generation build.

- [ ] Fix metadata links and authors first (Phase 2).
- [ ] Move the package to `dev.vornmc.stackabletools` at a major version.
- [ ] Set the Maven group to `dev.vornmc`.
- [ ] Keep the generation build; document it as an exception.
- [ ] Run the full build matrix, game tests and a publish dry run.

Verification:

- Every supported Fabric and NeoForge version builds.
- Game tests pass.
- A release dry run produces the expected artifacts and metadata.

### Phase 7 — Release and wiki consolidation

- [ ] Standardise tags and artifact names.
- [ ] Add a central support matrix to the wikis.
- [ ] Cross-link README, wiki and release pages.
- [ ] Run a release dry run for each mod.

### Phase 8 — Enforcement

- [ ] Add the pull request checklist to `AGENTS.md`.
- [ ] Add a metadata lint job (repository name, mod ID, package root, licence, description, topics, CI caller).
- [ ] Audit the organisation quarterly.
- [ ] Require `mod-template` for new mods.

## 5. Risks and compatibility

| Change | Risk | Rule |
| --- | --- | --- |
| Mod ID or data namespace change | High: breaks worlds, configs, datapacks and other mods | Only for unreleased mods or at a major version, with a migration and a compatibility alias |
| Java package rename | Medium: can break reflection, serialisation and mixin configs | Test world load, config load and all mixins |
| Maven group or artifact change | Low–medium: can break dependent builds | Check for dependents; keep the old coordinates for one release if needed |
| Config path change | Medium: silently resets settings | Read the old path, write the new one, keep a deprecation warning |
| Build system migration | High effort | New mods and Wayweaver first; Invsize and StackableTools later |
| Licence change | Legal | Require the copyright holder's explicit approval |
| Repository rename | Low: GitHub redirects | Update links and CI badges |
| CI centralisation | Low–medium | Pilot on one repository before rolling out |

## 6. Open decisions

1. **Namespace:** `dev.vornmc.<modid>` (recommended) or `dev.vorn.<modid>`?
2. **Repository rename:** rename `Invsize` to `InvSize` (recommended) or keep `Invsize`?
3. **Licence policy:** keep existing licences and use MIT for new mods (recommended), or standardise all mods on one licence now?
4. **Build standard:** Kotlin DSL + version catalog + Stonecutter, with documented exceptions for Invsize and StackableTools (recommended), or full build unification now?
5. **Wayweaver mod ID:** migrate to `wayweaver` now (recommended, unreleased) or keep `roads`?
6. **Migration scope:** phased — central, Wayweaver and GroundRules first, Invsize and StackableTools later (recommended), or migrate everything in one pass?
7. **Version tags:** `v<modversion>` with per-artifact suffixes (recommended) or one tag per loader and Minecraft version?

## 7. Success criteria

- Every mod repository has a description, homepage, topics, licence, README, `AGENTS.md`, `CHANGELOG.md` and CI.
- Every mod uses `dev.vornmc.<modid>` and a lowercase mod ID matching its repository name, or documents an approved exception.
- New mods start from `Vorn-MC/mod-template`.
- Reusable workflows build every supported loader and Minecraft version.
- Releases produce consistently named artifacts and publish to GitHub, Modrinth and CurseForge.
- The org README, profile, landing page, `AGENTS.md` mod matrix and wikis list every mod.
- No stale `YoannDev90` links or French-only design documents remain.
