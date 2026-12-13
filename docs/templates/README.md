# {{MOD_NAME}}

[![Loaders](https://img.shields.io/badge/Loaders-{{LOADERS}}-orange.svg?style=for-the-badge)](#version-support)
[![Minecraft](https://img.shields.io/badge/Minecraft-{{MINECRAFT}}-3C8527.svg?style=for-the-badge)](#version-support)
[![License](https://img.shields.io/badge/License-{{LICENSE}}-blue.svg?style=for-the-badge)](LICENSE)
[![GitHub Release](https://img.shields.io/github/v/release/Vorn-MC/{{REPO}}?style=for-the-badge)](https://github.com/Vorn-MC/{{REPO}}/releases)

{{DESCRIPTION}}

## Download

| Platform | Link |
| :--- | :--- |
| GitHub Releases | [Download the latest build](https://github.com/Vorn-MC/{{REPO}}/releases) |
| Modrinth | [Open the Modrinth page]({{MODRINTH_URL}}) |
| CurseForge | [Open the CurseForge page]({{CURSEFORGE_URL}}) |

## Features

- {{FEATURE_1}}
- {{FEATURE_2}}

## Version Support

| Minecraft | {{LOADER_HEADER}} |
| :--- | :---: |
| {{MINECRAFT}} | Yes |

## Installation

1. Install the loader and its dependencies.
2. Put the matching jar in the `mods/` folder.
3. Start the game or server once to generate the configuration.
4. Edit `config/{{MOD_ID}}/config.json` if needed.

## Configuration

The configuration file is `config/{{MOD_ID}}/config.json`.

```json
{}
```

## Commands

```text
/{{MOD_ID}}
```

## Build

```bash
./gradlew build
```

The jar is written to `build/libs/`.

## Licence

{{LICENSE}}. See [LICENSE](LICENSE).
