# AGENTS.md — Vorn-MC/{{REPO}}

{{DESCRIPTION}}

## Organisation-wide instructions

Read [Vorn-MC/.github/AGENTS.md](https://github.com/Vorn-MC/.github/blob/main/AGENTS.md) first. The shared rules apply here, especially:

- English only in code, comments, commit messages and documentation.
- Small, focused commits.
- Push the working branch after every commit so CI runs early.
- Never push directly to `main`; open the pull request early so each push triggers CI.

This file only adds repository-specific details.

## Layout

| Path | Purpose |
| --- | --- |
| `src/main/` | Mod sources and resources |
| `build.gradle.kts`, `gradle.properties` | Build logic and versions |
| `.github/workflows/` | CI callers |

## Build and check

```bash
./gradlew build
./gradlew test
```

## Rules

- Keep `gradle.properties` and `gradle/libs.versions.toml` in sync with the supported Minecraft and loader versions.
- Keep the mod ID and data namespace `{{MOD_ID}}` unless a migration is planned.
- Do not commit `build/`, `run/`, `.gradle/` or IDE files.
