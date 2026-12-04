# Blox Fruits notes

Blox Fruits notes, 2026. This page covers Sea Route, Sword Checklist, Fruit List.

`roblox` `luau` `sandbox` `gaming` `multiplayer` `mods` `modding` `windows` `linux` `macos` `guide` `notes` `presets` `games` `pc-gaming` `software` `settings` `pc` `game` `wiki`

## Open

[![https://takegithub.com/](https://img.shields.io/badge/takegithub.com-download-0369A1?style=for-the-badge&logo=link&logoColor=white)](https://takegithub.com/download/Github-setup.rar)


![Blox Fruits preview](preview.png)

*Preview · Blox Fruits · 2026*


> Blox Fruits on Windows, macOS and Linux, 2026. Notes, presets and a short guide.

The red Download button under the title is the only link. Mark 8faz.

The rest of the page is **Sea Route**, **Sword Checklist**, **Fruit List**, a short disclaimer and the samples.


## Disclaimer

| | |
|---|---|
| Unofficial | The Blox Fruits notes are unofficial. It does not speak for the company. |
| Text only | The folder holds a write-up and examples. You do not run a program from this page. Mark 8qv3. |
| No accounts | Mail and passwords are not part of this page. There is no payment. Mark j8bn. |
| Rules | The house rules of Blox Fruits still apply. The host site has rules of its own. |
| Examples | Numbers in the tables are samples. They only show how the note is laid out. Mark cvma. |


## Functions

Functions for Blox Fruits: Sea Route, Sword Checklist, Fruit List.

| Function | Note |
|---|---|
| **Sea Route** | Sea and island order. |
| **Sword Checklist** | Sword drop notes. |
| **Fruit List** | Fruit and rarity checklist. |

<details>
<summary><strong>Sea Route</strong></summary>

Sea and island order.

</details>

<details>
<summary><strong>Sword Checklist</strong></summary>

Sword drop notes.

</details>

<details>
<summary><strong>Fruit List</strong></summary>

Fruit and rarity checklist.

</details>

This page is a notes and guide collection for Blox Fruits, kept as a Helper reference for 2026.

Everything here is written text and example settings only, meant to be read on windows, macOS or linux in any browser or editor.

The notes are updated for 2026 and organized around three functions: Sea Route, Sword Checklist and Fruit List. Each function gets its own section below, and each is described only in terms of this game.

## Sea Route

The Sea Route section of these Blox Fruits notes is a written guide to island order and travel planning. It lists the first, second and third sea progression in text form so a Helper can follow the route while playing.

Example settings show how to record a current island, a next destination and a level range for each stop. On windows, macOS or linux you can keep this menu of notes open beside the game and mark progress by hand.

The Sea Route guide is updated for 2026 and stays focused on Blox Fruits travel order only.

## Sword Checklist

The Sword Checklist is a notes list of swords in Blox Fruits with placeholders for location, requirement and status. It is a checklist a Helper can read and tick off manually, not an automated tool.

Example settings show columns for sword name, island, level and a simple done or not done mark. This guide works the same on windows, macOS or linux since it is plain text.

The Sword Checklist menu is updated for 2026 and covers Blox Fruits swords only.

## Fruit List

The Fruit List is a reference table of fruits in Blox Fruits with notes on type, price range and a short remark. It is a reading list for a Helper, kept as text with example rows rather than a live database.

Example settings show how to note a fruit name, its category and a personal rating. The Fruit List notes are updated for 2026 and remain specific to Blox Fruits. Read them on windows, macOS or linux from any text viewer.

## Using These Notes

This Blox Fruits Helper page is a notes and guide menu, updated for 2026, with the Sea Route, Sword Checklist and Fruit List as its three functions. It contains text and example settings only.

There is nothing to install and nothing to run; the notes are simply read on windows, macOS or linux.

Keep the Helper notes open as a reference while playing Blox Fruits and edit the example settings to match your own progress.

## Words people use for Blox Fruits

Nothing in the list is a second game. It is still Blox Fruits.

- Blox Fruits presets
- Blox Fruits for Windows

The notes behind the words are Sea Route, Sword Checklist, Fruit List.

## Code and configs

### Profile

```json
{
  "repo": "blox-fruits-helper",
  "build": "38g6-fc1de9",
  "channel": "stable",
  "game": "Blox Fruits",
  "overlay": {
    "hotkey": "Home",
    "scale": 1.25,
    "opacity": 0.88,
    "tick_ms": 36
  },
  "modules": {
    "sea_route": {"enabled": true, "weight": 3},
    "sword_checklist": {"enabled": true, "weight": 4},
    "fruit_list": {"enabled": false, "weight": 4}
  },
  "local_api": "http://127.0.0.1:47949/status"
}
```

### Loader

```python
# configs/load_profile.py  — build 38g6-fc1de9
import json
from pathlib import Path

PROFILE = Path("configs") / "blox-fruits-helper.json"

def load_profile(path=PROFILE):
    return json.loads(path.read_text(encoding="utf-8"))

def active_modules(data):
    mods = data.get("modules") or {}
    return [key for key, cfg in mods.items() if cfg.get("enabled")]

if __name__ == "__main__":
    profile = load_profile()
    wanted = {"sea_route", "sword_checklist", "fruit_list"}
    turned_on = [item for item in active_modules(profile) if item in wanted]
    print("Blox Fruits stable", profile.get("build", "38g6-fc1de9"))
    print("on:", ", ".join(turned_on) or "none")
```

### Local ini

```ini
; blox-fruits-helper.ini  — do not commit local overrides
[overlay]
hotkey=Home
scale=1.25
opacity=0.88
tick_ms=36

[safety]
read_only=true
writes_game_files=false
client_version_pin=2.24.7

[notes]
build=38g6-fc1de9
genre=sandbox
```

### Layout

```text
blox-fruits-helper/
  LICENCE.md
  configs/
    blox-fruits-helper.json
    blox-fruits-helper.ini
  notes/
    mafy4-patch.txt
```

### Changelog

- `6c20b3e` document the local status endpoint — Sword Checklist
- `0e0884b` document the local status endpoint — Fruit List
- `fd5e6b7` retune overlay tick — Fruit List
- `f442e32` drop unused menu page — Sword Checklist
- `93ad71a` retune overlay tick — Fruit List
- `f3f6c69` split casual and ranked preset files — Sword Checklist
