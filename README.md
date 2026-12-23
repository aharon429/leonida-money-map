# Leonida Money Map

A free, fan-made GTA VI map of money spots, bank vaults, hideouts, rare cars and weapons. It has safe codes, chapter filters, an English/Hebrew toggle, and is built to use on your phone while you play.

**Unofficial.** This map is not affiliated with or endorsed by Rockstar Games or Take-Two Interactive. GTA and Grand Theft Auto are their trademarks.

## Found a wrong pin or a missing spot?

[Open an issue](../../issues/new). The fastest way is in the map itself:

- Every spot card has a **⚑ Report a problem with this spot** link. It opens an issue that already includes the spot's name and coordinates.
- If you've fixed pins with **Fix pin**, the spots list shows a **Send my pin fixes** button. It opens one issue with all your fixes in a table.

## Hosting (GitHub Pages)

1. Put these files in a public repo named `leonida-money-map`. Keep the folder layout exactly as it is (`index.html`, `overview.webp`, `og.png`, `t1/`, `t2/`, `t3/`, `src/`, `.nojekyll`).
2. In the repo, go to **Settings → Pages → Build and deployment**. Set Source to **Deploy from a branch**, Branch to **main**, and folder to **/ (root)**, then click **Save**.
3. After a minute or two the map is live at `https://<your-username>.github.io/leonida-money-map/`.

The link-preview image (`og:image` in `index.html`) and the report links (`REPO` near the top of the script in `index.html`) point to `aharon429/leonida-money-map`. If you use a different account or repo name, change both.

The GitHub website only lets you drag in 100 files at a time, and each tile folder has 157. Upload with GitHub Desktop or `git push` instead.

## Updating

The map's content lives in `src/` (`spots.json` for the spots, `he.json` for the Hebrew). Edit those files, then run `python3 src/check.py`, which rebuilds `index.html` and tests it, and push. See [UPDATING.md](UPDATING.md) for the fields and rules. A daily automated update follows the same rules. Visitors keep their own found marks, pin fixes, photos and language choice, because those are saved in their browser.

## Privacy

There's no tracking, no account and no server. Found marks, pin fixes, the chosen chapter, language and photos stay in the visitor's browser. Nothing leaves the device unless the visitor opens a GitHub issue themselves.

## Credits

See [CREDITS.md](CREDITS.md).
