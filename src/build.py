#!/usr/bin/env python3
"""Builds ../index.html from the files in this folder.

    python3 src/build.py

spots.json   every spot (see UPDATING.md for the fields)
he.json      Hebrew text: English string -> Hebrew string
tiles.json   which basemap tiles exist (don't edit)
template.html  the page; data is injected at /*DATA*/ /*EXTRA*/ /*WHEN*/ /*HE*/ /*TILES*/
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f) if name.endswith(".json") else f.read()


def build():
    spots = load("spots.json")
    he = load("he.json")
    tiles = load("tiles.json")
    tpl = load("template.html")

    rows, ex, when = [], {}, {}
    for s in spots:
        d = {"n": s["n"], "cat": s["cat"], "a": s["a"], "x": s["gx"], "y": -s["gy"]}
        for k in ("lo", "hi", "txt", "tag", "sec", "note", "steps"):
            if s.get(k) is not None:
                d[k] = s[k]
        rows.append(json.dumps(d, ensure_ascii=False))
        e = {"g": [s["gx"], s["gy"]], "p": s.get("p", "r")}
        for k in ("near", "code", "where", "clue", "src"):
            if s.get(k) is not None:
                e[k] = s[k]
        ex[s["n"]] = e
        when[s["n"]] = [s["ch"], 1 if s.get("any") else 0, s.get("u", "")]

    out = (tpl.replace("/*DATA*/", ",\n".join(rows))
              .replace("/*EXTRA*/", json.dumps(ex, ensure_ascii=False))
              .replace("/*WHEN*/", json.dumps(when, ensure_ascii=False))
              .replace("/*HE*/", json.dumps(he, ensure_ascii=False))
              .replace("/*TILES*/", json.dumps(tiles)))
    out = "\n".join(l for l in out.split("\n") if 'name="claude:search"' not in l)
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    print(f"built index.html with {len(spots)} spots")


if __name__ == "__main__":
    build()
    sys.exit(0)
