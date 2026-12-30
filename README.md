# Violet Eclipse + Voxi Crimson

Two dark Discord colour themes and matching **Discord in-app UI icon packs** for JaPatch.

## Themes

| Theme | Style | Install URL |
|---|---|---|
| Violet Eclipse | Deep violet surfaces with lavender accents | [theme.json](https://raw.githubusercontent.com/PurrrrpuleVoxi/violet-eclipse-japatch/main/theme.json) |
| Voxi Crimson | Near-black surfaces with ruby/crimson accents | [crimson.json](https://raw.githubusercontent.com/PurrrrpuleVoxi/violet-eclipse-japatch/main/crimson.json) |

To install, enable JaPatch's **Custom themes** patch, then add the relevant raw JSON URL in Discord's theme settings.

## Discord UI icon packs

These replace icons **inside Discord itself**—navigation, channels, chat, settings, media, profile and common actions. They are not Android home-screen icons.

- [Voxi Crimson icon pack](https://raw.githubusercontent.com/PurrrrpuleVoxi/violet-eclipse-japatch/main/icon-packs/packs/crimson/)
- [Violet Eclipse icon pack](https://raw.githubusercontent.com/PurrrrpuleVoxi/violet-eclipse-japatch/main/icon-packs/packs/violet-eclipse/)
- [Icon pack catalogue](icon-packs/list.json)
- [Icon pack installation guide](icon-packs/README.md)

Enable JaPatch's **Icon packs** patch and install one of the Themes+-format packs. Discord tints the monochrome glyphs using its UI colours.

## Repository contents

- `theme.json` — Violet Eclipse colour theme.
- `crimson.json` — Voxi Crimson colour theme.
- `icon-packs/` — Themes+ compatible Discord UI icon packs, catalogue and generator.
- `preview.svg` — Violet Eclipse palette preview.

## Compatibility

Theme files use the legacy Vendetta-style JSON spec 2 format supported by JaPatch's Custom themes patch. Icon packs use the Themes+ layout supported by JaPatch's Icon packs patch. Discord and patch updates can change compatibility; use a matching JaPatch build.

Created for the Voxi theme collection by @PurrrrpuleVoxi.