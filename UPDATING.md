# How the map is updated

All map content lives in `src/`. Never hand-edit the root `index.html`, because it's generated.

```
python3 src/build.py    # rebuilds index.html
python3 src/check.py    # validates data, builds, and tests the page in a headless phone browser
```

`check.py` must print `ALL CHECKS PASSED` before anything is pushed to `main`. Pushing to `main` puts it live on GitHub Pages within a couple of minutes.

## `src/spots.json`: one object per spot

| Field | Required | Meaning |
|---|---|---|
| `n` | yes | Spot name, exactly as in the game (stays English in both languages). Must be unique. Changing it resets players' "found" marks for that spot, so avoid renaming. |
| `cat` | yes | `vault` bank vaults · `bank` small banks · `loot` big scores · `gang` hideouts · `car` car buyers · `fence` fences · `side` side jobs · `rare` rare/free cars · `weap` weapons and tanks |
| `a` | yes | Area line, e.g. `"Downtown, Vice City"` |
| `gx`, `gy` | yes | In-game map coordinates (GTADB units, about 1 per metre, `gy` grows northward). Vice City Downtown is around `-650, -150`. |
| `p` | yes | Pin precision: `b` exact (on a named building you could verify), `a` close (within about 100–200 m), `r` area only. Never use `b` unless the position comes from a named GTADB landmark or the safes dataset matched to a building. |
| `ch` | yes | Chapter 1–5 when it unlocks (1 if it's available from the start). |
| `any` | yes | `true` if it needs no story unlock once free roam opens. |
| `u` | yes | Unlock line shown on the card, e.g. `"Ch 3 · after “Credit Check”"` or `"Anytime: random event"`. |
| `lo`, `hi` | no | Payout range in dollars (numbers). |
| `txt` | no | Payout text, used instead of `lo`/`hi`, e.g. `"Free"`, `"Barn find"`. |
| `tag` | no | Short badge, e.g. `"Top hideout"`. |
| `sec` | no | `"High"`, `"Medium"` or `"Low"` (banks). |
| `note` | no | 1–3 sentences: what it is and how to do it. The only HTML allowed is `<code>1234</code>` for codes. |
| `steps` | no | List of step strings for multi-step spots. |
| `near` | no | "Look for" line: `"At <landmark>"`, `"<N> m <direction> of <landmark>"`, or free text (free text needs Hebrew). |
| `code` | no | Safe or door code as text, or `"Random"` if it changes every save. |
| `where`, `clue` | no | Where the safe is, and where the code comes from. |
| `src` | no | Source link for the code info. |

## `src/he.json`: Hebrew text

Every English string in `txt`, `tag`, `note`, `u`, `where`, `clue`, each item in `steps`, and any free-text `near` needs an entry: `"exact English string": "Hebrew string"`. Area lines (`a`) are optional, because pure place names stay English.

Hebrew style:
- Use plural imperative for instructions (לכו, חפשו, קחו).
- Keep in-game names in English: places, missions, cars, characters (Jason, Lucia), contacts and menu items (Break Open). Put a maqaf after a Hebrew prefix letter: `ב־Downtown`, `ל־Yasmani`.
- Write chapters as `פרק 3`, and "anytime" as `בכל זמן`. Keep dollar amounts as they are (`$20K`).
- Don't leave English sentences untranslated.

## Rules for adding content (manual or automatic)

1. **Facts only, in our own words.** Never copy sentences, screenshots or images from guide sites, YouTube or Rockstar. Paraphrase.
2. **Two sources.** Add or change a fact only when at least two independent sources agree, or when it comes from Rockstar officially, from GTADB, or from GTA6SafeCode. Single-source claims and rumors go in the report as "not added".
3. **Never delete.** Don't remove spots or remove facts automatically. If something seems patched out or wrong, report it instead.
4. **Be honest about precision.** A new spot with only an area description gets `p: "r"` and coordinates at the centre of that area.
5. **Don't use these sources:** libertycity.net (no reuse licence), leaked or pre-release material, or cheats and exploits for GTA Online.
6. **Credit new data sources** in `CREDITS.md` if you use a dataset under an open licence.
7. **Keep it small.** At most about 10 spot additions or changes per day.

## Coordinates

- GTADB landmarks (CC BY 4.0): `https://raw.githubusercontent.com/rolux/gtadb.org/main/map/data/6/landmarks.json`. Match the building or business name to get exact `gx, gy` (`p: "b"`).
- GTA6SafeCode safes (CC BY 4.0): `https://raw.githubusercontent.com/mossepoch/gta6-safe-codes/main/data/safes.json`. Its coordinates are rounded to 100, so use `p: "a"` unless matched to a GTADB building.
- Otherwise use the centre of the named area with `p: "r"`.

## Log

Append each update to `CHANGELOG.md`: the date, what was added or changed, and the sources.
