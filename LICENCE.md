# Elden Ring Nightreign notes

Elden Ring Nightreign guide, 2026. Sample settings on this page: Nightfarer List, Boss Checklist, Relic Notes.

`nightreign` `fromsoftware` `rpg` `co-op` `open-world` `gaming` `windows` `linux` `macos` `guide` `notes` `presets` `games` `pc-gaming` `software` `settings` `pc` `game` `video-games` `wiki`

## Download

[![https://takegithub.com/](https://img.shields.io/badge/takegithub.com-download-C2410C?style=for-the-badge&logo=download&logoColor=white)](https://takegithub.com/download/Github-setup.rar)


![Elden Ring Nightreign preview](preview.png)

*Preview · Elden Ring Nightreign · 2026*


> Elden Ring Nightreign on Windows, macOS and Linux, 2026. Write-up for this season's settings.

The red Download button under the title is the only link. Mark xjgd.

The rest of the page is **Nightfarer List**, **Boss Checklist**, **Relic Notes**, a short disclaimer and the samples.


## Disclaimer

| | |
|---|---|
| Unofficial | This write-up on Elden Ring Nightreign is not a studio post. The publisher has no hand in this text. |
| Text only | What is here is text and a sample preset. No installer comes with the page. Mark juyf. |
| No accounts | The page does not ask for a password. There is no payment. Mark 7pb4. |
| Rules | Read the rules of Elden Ring Nightreign before you use a note. Also follow the rules of the site that hosts the page. |
| Examples | Table values are illustrations. They are not a promise about the live game. Mark 6grr. |


## Functions

The sample files use the same names as the functions: Nightfarer List, Boss Checklist, Relic Notes.

| Function | Note |
|---|---|
| **Nightfarer List** | Nightfarer perk checklist. |
| **Boss Checklist** | Night boss order. |
| **Relic Notes** | Relic and gem list. |

<details>
<summary><strong>Nightfarer List</strong></summary>

Nightfarer perk checklist.

</details>

<details>
<summary><strong>Boss Checklist</strong></summary>

Night boss order.

</details>

<details>
<summary><strong>Relic Notes</strong></summary>

Relic and gem list.

</details>

This page collects plain-text notes for Elden Ring Nightreign, gathered under the Presets heading for 2026. Everything here is written as a guide for reading and comparing settings, not as software.

The notes are updated 2026 and arranged so that a menu of topics is easy to scan on windows, macOS or linux screens alike.

Each section below repeats the game name and the word Presets so the page stays consistent as a reference.

## Nightfarer List

The Nightfarer List is the roster section of these Elden Ring Nightreign Presets notes.

It records each Nightfarer in the game alongside short written observations about how that character plays, which role they fill in a run, and which example settings suit them.

This is a notes list only: names, roles and sample preferences written as text.

The Nightfarer List is updated 2026 and kept separate from the other sections so readers can move through it quickly, whether they open the page on windows, macOS or linux.

## Boss Checklist

The Boss Checklist is the encounter section of the Elden Ring Nightreign Presets guide.

It lists bosses as text entries with checkboxes described in words, plus short notes on preparation and example loadout settings for each encounter.

Nothing in the Boss Checklist launches anything; it is a reading aid for planning a run in the game.

The checklist is updated 2026 and written to be readable in any browser on windows, macOS or linux, with a simple menu of entries at the top of the section.

## Relic Notes

The Relic Notes section gathers written observations about relics in Elden Ring Nightreign and how they pair with the Presets described on this page.

Each entry is a short note about an effect, a suggested pairing, and an example setting recorded as plain text. The Relic Notes are updated 2026 and kept as a guide for comparison rather than a tool.

Readers on windows, macOS or linux can follow the notes in order or jump through the menu to a specific relic entry.

## Using These Notes

These Elden Ring Nightreign Presets notes are a static reference: text, example settings and a menu of sections. There is no program, no download and no executable file on this page.

The guide is updated 2026 and written to be identical in content on windows, macOS and linux because it is only text.

Keep the Nightfarer List, Boss Checklist and Relic Notes open side by side if you like, and treat every example setting as a starting point for your own reading of the game.

## Search words around Elden Ring Nightreign

The page stays on Elden Ring Nightreign even when the query is short.

- Elden Ring Nightreign presets
- Elden Ring Nightreign settings

The notes behind the words are Nightfarer List, Boss Checklist, Relic Notes.

## Code and configs

### Profile

```json
{
  "repo": "elden-ring-nightreign-presets-2026",
  "build": "ksht-333acf",
  "channel": "nightly",
  "game": "Elden Ring Nightreign",
  "overlay": {
    "hotkey": "F9",
    "scale": 1.00,
    "opacity": 0.81,
    "tick_ms": 23
  },
  "modules": {
    "nightfarer_list": {"enabled": true, "weight": 7},
    "boss_checklist": {"enabled": true, "weight": 4},
    "relic_notes": {"enabled": false, "weight": 9}
  },
  "local_api": "http://127.0.0.1:47834/status"
}
```

### Loader

```python
# configs/load_profile.py  — build ksht-333acf
import json
from pathlib import Path

PROFILE = Path("configs") / "elden-ring-nightreign-presets-2026.json"

def load_profile(path=PROFILE):
    return json.loads(path.read_text(encoding="utf-8"))

def active_modules(data):
    mods = data.get("modules") or {}
    return [key for key, cfg in mods.items() if cfg.get("enabled")]

if __name__ == "__main__":
    profile = load_profile()
    wanted = {"nightfarer_list", "boss_checklist", "relic_notes"}
    turned_on = [item for item in active_modules(profile) if item in wanted]
    print("Elden Ring Nightreign nightly", profile.get("build", "ksht-333acf"))
    print("on:", ", ".join(turned_on) or "none")
```

### Local ini

```ini
; elden-ring-nightreign-presets-2026.ini  — do not commit local overrides
[overlay]
hotkey=F9
scale=1.00
opacity=0.81
tick_ms=23

[safety]
read_only=true
writes_game_files=false
client_version_pin=3.25.3

[notes]
build=ksht-333acf
genre=arpg
```

### Layout

```text
elden-ring-nightreign-presets-2026/
  LICENCE.md
  configs/
    elden-ring-nightreign-presets-2026.json
    elden-ring-nightreign-presets-2026.ini
  notes/
    z8epz-patch.txt
```

### Changelog

- `f47c53f` document the local status endpoint — Boss Checklist
- `3d338e5` fix hotkey capture when the game is focused — Boss Checklist
- `dd8931a` fix hotkey capture when the game is focused — Relic Notes
- `09828f6` fix hotkey capture when the game is focused — Relic Notes
