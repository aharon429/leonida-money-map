#!/usr/bin/env python3
"""Checks the data, builds the page and tests it. Exit code 0 = safe to push.

    python3 src/check.py

1. spots.json is valid (fields, categories, coordinates, unique names, Hebrew present)
2. build.py runs and the page's script has no syntax errors (needs node)
3. headless phone test: page loads with no errors, every spot is listed, and every
   card opens in English and in Hebrew without errors or "undefined"
   (needs Python playwright + chromium; skipped with a warning if missing)
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CATS = {"vault", "bank", "loot", "gang", "car", "fence", "side", "rare", "weap"}
NEEDS_HE = ("txt", "tag", "note", "u", "where", "clue")
NEAR_RE = re.compile(r"^(At .+|\d+ m (north|south|east|west|northeast|northwest|southeast|southwest) of .+)$")
errors = []


def err(msg):
    errors.append(msg)


def check_data():
    spots = json.load(open(os.path.join(HERE, "spots.json"), encoding="utf-8"))
    he = json.load(open(os.path.join(HERE, "he.json"), encoding="utf-8"))
    names = set()
    for i, s in enumerate(spots):
        tag = f"spot #{i} ({s.get('n', '?')})"
        for k in ("n", "cat", "a", "gx", "gy", "p", "ch", "u"):
            if s.get(k) in (None, ""):
                err(f"{tag}: missing '{k}'")
        if s.get("n") in names:
            err(f"{tag}: duplicate name")
        names.add(s.get("n"))
        if s.get("cat") not in CATS:
            err(f"{tag}: bad cat '{s.get('cat')}'")
        if s.get("p") not in ("b", "a", "r"):
            err(f"{tag}: p must be b, a or r")
        if not isinstance(s.get("ch"), int) or not 1 <= s["ch"] <= 5:
            err(f"{tag}: ch must be 1-5")
        gx, gy = s.get("gx", 0), s.get("gy", 0)
        if not (-11264 <= gx <= 4096 and -9216 <= gy <= 11264):
            err(f"{tag}: coordinates {gx},{gy} are off the map")
        for k in ("lo", "hi"):
            if k in s and not isinstance(s[k], (int, float)):
                err(f"{tag}: {k} must be a number")
        for k in NEEDS_HE:
            v = s.get(k)
            if v and v not in he:
                err(f"{tag}: no Hebrew for {k}: {v[:60]!r}")
        for st in s.get("steps") or []:
            if st not in he:
                err(f"{tag}: no Hebrew for step: {st[:60]!r}")
        nr = s.get("near")
        if nr and nr not in he and not NEAR_RE.match(nr):
            err(f"{tag}: 'near' needs Hebrew or the 'At X' / 'N m east of X' form")
        for k in ("note", "where", "clue", "txt", "tag", "u") + tuple(f"s{j}" for j in range(9)):
            v = s.get(k) if not k.startswith("s") or k == "src" else None
            if isinstance(v, str) and re.search(r"<(?!/?code>)", v):
                err(f"{tag}: HTML is not allowed in {k} (only <code>digits</code>)")
    return spots


def check_build():
    r = subprocess.run([sys.executable, os.path.join(HERE, "build.py")], capture_output=True, text=True)
    if r.returncode:
        err("build failed: " + r.stderr[-400:])
        return
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    js = re.findall(r"<script>(.*?)</script>", html, re.S)[-1]
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(js)
    try:
        r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
        if r.returncode:
            err("script syntax error: " + r.stderr[-400:])
    except FileNotFoundError:
        print("WARNING: node not found, skipped syntax check")


def check_browser(n_spots):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("WARNING: playwright not installed, skipped browser test")
        return
    url = "file://" + os.path.join(ROOT, "index.html")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        page_errors = []
        pg.on("pageerror", lambda e: page_errors.append(str(e)))
        pg.goto(url)
        pg.wait_for_timeout(800)
        for lang in ("en", "he"):
            pg.evaluate(f"localStorage.clear();localStorage.setItem('lmap-lang',JSON.stringify('{lang}'));localStorage.setItem('lmap-welcomed','1')")
            pg.reload()
            pg.wait_for_timeout(600)
            rows = pg.locator(".row").count()
            if rows != n_spots:
                err(f"[{lang}] list shows {rows} spots, expected {n_spots}")
            bad = pg.evaluate("""async()=>{const out=[];const rows=[...document.querySelectorAll('.row')];
              for(const r of rows){const i=r.dataset.i;document.querySelector(`.row[data-i="${i}"]`).click();
                await new Promise(z=>setTimeout(z,5));const t=document.querySelector('#card').innerText;
                if(/undefined|NaN|\\[object/.test(t))out.push(t.split('\\n').slice(0,3).join(' / '))}
              return out}""")
            for t in bad:
                err(f"[{lang}] card shows undefined/NaN: {t[:90]}")
        for e in page_errors:
            err("page error: " + e[:300])
        b.close()


if __name__ == "__main__":
    spots = check_data()
    if not errors:
        check_build()
    if not errors:
        check_browser(len(spots))
    if errors:
        print("CHECK FAILED:")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print(f"ALL CHECKS PASSED ({len(spots)} spots)")
