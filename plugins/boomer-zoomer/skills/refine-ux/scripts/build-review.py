#!/usr/bin/env python3
"""Package matched local captures and annotations as a private, offline review."""

import argparse
import base64
import json
import math
from pathlib import Path


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "review.html"
TOKEN = "__BZ_RUN_JSON__"
TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
         ".webp": "image/webp", ".mp4": "video/mp4", ".webm": "video/webm"}
POLICY = ("<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; "
          "script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; "
          "media-src data: blob:; font-src data:; form-action 'none'; base-uri 'none'\">")


def require(valid, message):
    if not valid:
        raise ValueError(message)


def fields(obj, required, optional=()):
    require(isinstance(obj, dict), "expected object")
    result = {}
    for key in (*required, *optional):
        if key in optional and key not in obj:
            continue
        value = obj.get(key)
        require(isinstance(value, str) and value.strip(), f"expected text for {key}")
        result[key] = value
    return result


def file_under(root, name):
    require(isinstance(name, str) and name and not Path(name).is_absolute(),
            "assets must use relative paths")
    path = (root / name).resolve()
    require(root in path.parents and path.is_file(), f"missing or outside run directory: {name}")
    return path


def capture(root, raw):
    result = fields(raw, (), ("alt",))
    for key in ("image", "video"):
        if key in raw:
            path = file_under(root, raw[key])
            mime = TYPES.get(path.suffix.lower(), "")
            require(mime.startswith(key + "/"), f"unsupported {key} format: {path.name}")
            data = base64.b64encode(path.read_bytes()).decode("ascii")
            require(data, f"empty capture: {path.name}")
            result[key] = f"data:{mime};base64,{data}"
    require("image" in result or "video" in result, "each view needs an image or video")
    return result


def note(raw):
    result = fields(raw, ("title", "before", "after", "why"), ("tradeoff",))
    for side in ("left", "right"):
        if side not in raw:
            continue
        r = raw[side]
        require(isinstance(r, list) and len(r) == 4 and
                all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in r) and
                r[2] * r[3] > 0 and r[0] + r[2] <= 100 and r[1] + r[3] <= 100,
                f"{side} must be [x,y,width,height] within 0–100%")
        result[side] = r
    return result


def scores(raw):
    result = fields(raw, (), ("choice",))
    maximum = raw["max"]
    require(type(maximum) is int and maximum in range(0, 9, 2), "invalid visual maximum")
    result["max"] = maximum
    for key, limit in (("core", 100), ("visual", maximum), ("task", None)):
        pair = raw[key]
        require(isinstance(pair, list) and len(pair) == 2, f"expected a pair for {key}")
        for val in pair:
            if key == "task":
                require(isinstance(val, str) and val.strip(), "expected task outcome text")
            else:
                require(val is None or (type(val) in (int, float) and 0 <= val <= limit),
                        f"invalid {key} score")
        result[key] = pair
    return result


def key_changes(raw, result, playable):
    """Only feature comparisons a reader can inspect on the opening pair."""
    if "key_changes" not in raw and "blocker" not in raw:
        return
    keys = raw.get("key_changes")
    require(isinstance(keys, list) and 1 <= len(keys) <= 3 and
            all(isinstance(k, str) for k in keys) and len(set(keys)) == len(keys),
            "key_changes requires one to three distinct screen IDs")
    if "blocker" in raw:
        require(raw["blocker"] in keys and result.get("warning"),
                "blocker needs a warning and a screen in key_changes")
        result["blocker"] = raw["blocker"]
    start = playable[result["selected"] or max(playable)]
    notes = start["comparisons"].get("0", {})
    for key in keys:
        require(key in playable[0]["views"] and key in start["views"],
                f"key_changes needs matched opening captures for {key}")
        require(key in notes and (notes[key] or key == result.get("blocker")),
                f"key_changes needs opening comparison notes for {key}")
    result["key_changes"] = keys


def prepare(raw, root, live=False):
    """Allowlist display fields. Never ship the reviewer ledger in the viewer."""
    result = fields(raw, ("title",), ("warning",))
    if raw.get("recommendation") == "withheld":
        reason = raw.get("final", {}).get("reason", "")
        result["warning"] = " ".join(filter(None, ("Recommendation withheld.", reason,
                                                  result.get("warning"))))
    screens = [fields(s, ("id", "title")) for s in raw["screens"]]
    ids = {s["id"] for s in screens}
    require(ids and len(ids) == len(screens), "need unique screen IDs")
    versions, playable = [], {}
    last = -1
    for row in raw["versions"]:
        v = fields(row, ("status",), ("summary", "reason"))
        num, parent = row["id"], row["parent"]
        require(type(num) is int and num > last, "version IDs must increase from 0")
        last = num
        if num == 0:
            require(v["status"] == "original" and parent is None, "0 must be the original")
        else:
            require(type(parent) is int and parent in playable, f"unknown parent for {num}")
            require(v["status"] in ("accepted", "held", "rejected", "variant", "verification"),
                    f"invalid status for {num}")
        v.update(id=num, parent=parent, views={}, comparisons={})
        if v["status"] == "verification":
            continue
        if row.get("playable") is False:
            require(v["status"] in ("held", "rejected") and v.get("reason"),
                    f"only held or rejected versions with a reason can be unplayable: {num}")
            result["warning"] = (result.get("warning", "") +
                                 f" Iteration {num} unavailable. " + v["reason"]).strip()
            continue
        require("summary" in v, f"expected a summary for {num}")
        if live and "live" in row:
            path = file_under(root, row["live"])
            require(path.suffix.lower() in (".html", ".htm"), "live must be a local HTML file")
            html = path.read_text(encoding="utf-8-sig")
            v["live"] = "<!doctype html>" + POLICY + html
        for screen, view in row["views"].items():
            require(screen in ids, f"unknown screen: {screen}")
            v["views"][screen] = capture(root, view)
        require(v["views"], f"no matched captures for version {num}")
        for before, changes in row.get("comparisons", {}).items():
            require(before in (str(parent), "0") and int(before) in playable,
                    f"invalid comparison {before} to {num}")
            comparison = {}
            for screen, notes in changes.items():
                require(screen in ids and isinstance(notes, list), f"invalid notes for {screen}")
                for n in notes:
                    for side, source in (("left", playable[int(before)]), ("right", v)):
                        require(side not in n or screen in source["views"],
                                f"{screen} pin on missing {side} capture")
                comparison[screen] = [note(n) for n in notes]
            v["comparisons"][before] = comparison
        if "scores" in row:
            v["scores"] = scores(row["scores"])
        versions.append(v)
        playable[num] = v
    selected = raw["selected"]
    require(type(selected) is int and selected in playable and
            playable[selected]["status"] in ("original", "accepted"), "invalid selected version")
    result.update(screens=screens, selected=selected, versions=versions)
    key_changes(raw, result, playable)
    return result


def build(source, live=False, fragment=False):
    raw = json.loads(source.read_text(encoding="utf-8"))
    data = prepare(raw, source.resolve().parent, live)
    template = TEMPLATE.read_text(encoding="utf-8")
    require(template.count(TOKEN) == 1, "invalid viewer template")
    payload = json.dumps(data, separators=(",", ":"), allow_nan=False).replace("<", r"\u003c")
    body = template.replace(TOKEN, payload)
    if fragment:
        return body
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Design review</title><style>body{margin:0;color-scheme:light dark;'
            'background:Canvas;color:CanvasText}</style></head><body>' + body + '</body></html>\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--live", action="store_true", help="embed trusted standalone simulations")
    parser.add_argument("--fragment", action="store_true", help="emit an inline fragment")
    args = parser.parse_args()
    try:
        require(args.output.suffix.lower() == ".html", "output must end in .html")
        body = build(args.run, args.live, args.fragment)
        with args.output.open("x", encoding="utf-8") as f:
            f.write(body)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
