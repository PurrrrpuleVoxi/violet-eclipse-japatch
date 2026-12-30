# Discord UI icon packs

These are **in-app Discord interface icon packs** for JaPatch's **Icon packs** patch. They are not Android launcher icons.

## Included packs
- **Voxi Crimson** — a crisp outline set for the crimson theme.
- **Violet Eclipse** — the same icon language for the purple theme.

Both use the Themes+ pack layout. Icons are monochrome line art; Discord applies its own tint, so the active theme supplies the accent colour.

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
The generator creates original 72×72 transparent PNGs using Discord asset names. Discord keeps its stock icon for any asset not included. Install Python 3 and cairosvg, then run `python icon-packs/generate.py`.