# Discord UI icon packs

These are **in-app Discord interface icon packs** for JaPatch's **Icon packs** patch. They are not Android launcher icons. The artwork uses a custom layered neon treatment: deep shadow, crimson or violet gradient stroke, pale inner highlight, and corner-bracket detailing.

## Included packs
- **Voxi Crimson** — a crisp outline set for the crimson theme.
- **Violet Eclipse** — the same icon language for the purple theme.

Both use the Themes+ pack layout. The packs include the same Discord UI glyph coverage in two distinct colour treatments: crimson/rose for Voxi Crimson and electric violet/lavender for Violet Eclipse.

## Install
1. Enable **Icon packs** in JaPatch.
2. Open Discord → User Settings → Appearance → Icon packs (menu wording can vary by JaPatch build).
3. Add the pack from the catalogue or its direct GitHub folder URL.
4. Select the pack and reload if prompted.

Catalogue: [list.json](./list.json)

Direct folders:
- Crimson: https://raw.githubusercontent.com/PurrrrpuleVoxi/violet-eclipse-japatch/main/icon-packs/packs/crimson/
- Violet Eclipse: https://raw.githubusercontent.com/PurrrrpuleVoxi/violet-eclipse-japatch/main/icon-packs/packs/violet-eclipse/

## Build
The generator creates 72×72 transparent PNG replacements using Discord asset names. Each icon is rendered in three visual layers with a theme-specific gradient and custom corner detailing. Discord keeps its stock icon for any asset not included. Install Python 3 and cairosvg, then run `python icon-packs/generate.py`.