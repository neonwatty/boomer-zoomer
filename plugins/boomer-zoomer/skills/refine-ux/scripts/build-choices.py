#!/usr/bin/env python3
"""Package a blind round of trusted offline HTML options, or record an owner's pick."""

import argparse
import base64
import hashlib
import json
import secrets
from pathlib import Path

from score import compare, read_card, summarize, unique_keys


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "choices.html"
TOKEN = "__BZ_CHOICES__"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def write(path, record):
    with path.open("x", encoding="utf-8") as file:
        json.dump(record, file, indent=2, ensure_ascii=False)
        file.write("\n")


def text(value):
    require(isinstance(value, str) and value.strip(), "expected nonempty text")
    return value.strip()


def screens(raw):
    require(isinstance(raw, list) and raw, "need matched screens")
    result = []
    for screen in raw:
        w, h = screen["width"], screen["height"]
        require(all(type(n) is int and n > 0 for n in (w, h)), "invalid viewport")
        item = dict(label=text(screen["label"]), width=w, height=h)
        if "storage" in screen:
            storage = screen["storage"]
            require(isinstance(storage, dict) and all(isinstance(v, str) for v in storage.values()),
                    "screen storage must be a map of strings")
            item["storage"] = storage
        result.append(item)
    require(len({s["label"] for s in result}) == len(result), "duplicate screen label")
    return result


def asset(root, name, hashes):
    name = text(name)
    path = (root / name).resolve()
    require(not Path(name).is_absolute() and root in path.parents and path.is_file(),
            f"expected a file inside the round folder: {name}")
    data = path.read_bytes()
    require(data.strip(), f"empty file: {name}")
    hashes[name] = digest(data)
    return path, data


def preview(root, name, hashes):
    path, data = asset(root, name, hashes)
    require(path.suffix.lower() == ".html", "use standalone HTML views")
    data.decode("utf-8")
    return base64.b64encode(data).decode("ascii")


def reviewer(raw, options):
    if raw is None:
        return None
    ids = raw["picks"]
    eligible = {entry["id"] for entry, _ in options}
    require(isinstance(ids, list) and all(uid in eligible for uid in ids)
            and len(set(ids)) == len(ids), "invalid independent pick")
    return dict(picks=ids, why=text(raw["why"]))


def continuation(entry, hashes):
    return dict(id=entry["id"], views=[
        dict(path=name, sha256=hashes[text(name)]) for name in entry["views"]
    ])


def check_parent(root, filename, hashes, entry):
    prior = read(asset(root, filename, hashes)[0])
    parent = prior.get("continuation")
    require(parent and prior["picks"] == [parent["id"]], "resolve a tie or none before continuing")
    expected = [view["sha256"] for view in parent["views"]]
    actual = continuation(entry, hashes)
    require([view["sha256"] for view in actual["views"]] == expected,
            "incumbent must match the chosen views in order")


def prepare(path):
    raw = read(path)
    views = screens(raw["screens"])
    hashes, seen, options, omitted = {}, set(), [], []
    reference = None
    entries = raw["entries"]
    require(isinstance(entries, list), "expected a list of entries")
    for i, entry in enumerate(entries):
        uid, status = text(entry["id"]), entry["status"]
        require(uid not in seen, "duplicate entry ID")
        seen.add(uid)
        require(status in ("pass", "risk", "fail", "missing"), "unknown verification status")
        asset(path.parent, entry["evidence"], hashes)
        info = dict(id=uid, status=status, evidence=entry["evidence"])
        if status in ("fail", "missing"):
            require(i > 0, "verify the baseline before comparing")
            omitted.append(info)
            continue
        files = entry["views"]
        require(isinstance(files, list) and len(files) == len(views), "unmatched views")
        payload = [preview(path.parent, file, hashes) for file in files]
        require(all(payload != other for _, other in options), "duplicate set of views")
        card = None
        if entry.get("card") is not None:
            card = read_card(asset(path.parent, entry["card"], hashes)[0])
            if reference is not None:
                compare(reference, card)  # Same applicability, no score-based selection.
            reference = card
        info.update(views=files, score=summarize(card) if card else None)
        options.append((info, payload))
    require(2 <= len(options) <= 10, "need 2–10 distinct eligible options")
    if "from_selection" in raw:
        check_parent(path.parent, raw["from_selection"], hashes, options[0][0])
    vote = reviewer(raw.get("reviewer"), options)
    return dict(task=text(raw["task"]), screens=views), options, omitted, hashes, vote


def encode(public, options):
    data = dict(public, options=[payload for _, payload in options])
    return json.dumps(data).replace("<", "\\u003c").encode("utf-8")


def package(path, folder):
    public, options, omitted, hashes, vote = prepare(path)
    public["ballot"] = secrets.token_hex(5)
    baseline = options[0][0]["id"]
    secrets.SystemRandom().shuffle(options)
    template = TEMPLATE.read_text(encoding="utf-8")
    require(template.count(TOKEN) == 1, "invalid choices template")
    page = template.encode("utf-8").replace(TOKEN.encode(), encode(public, options))
    key = dict(ballot=public["ballot"], baseline=baseline, reviewer=vote,
               options=[info for info, _ in options], omitted=omitted,
               manifest=digest(path.read_bytes()), inputs=hashes, review=digest(page))
    folder.mkdir(mode=0o700)
    write(folder / "key.json", key)
    (folder / "review.html").write_bytes(page)
    print(folder / "review.html", "· Ballot", public["ballot"])


def reveal(options, ids, vote):
    """Keep preference, blind judgment, safety and two score dimensions independent."""
    rows = []
    for number, entry in enumerate(options, 1):
        uid = entry["id"]
        score = entry["score"] or {}
        rows.append(dict(number=f"{number:02d}", id=uid, owner=uid in ids,
                         reviewer=uid in vote["picks"] if vote else None,
                         core_percent=score.get("core_percent"), visual=score.get("delight"),
                         status=entry["status"], evidence=entry["evidence"]))
    return rows


def record(path, folder, ballot, picks, why):
    key = read(folder / "key.json")
    require(ballot == key["ballot"], "use the ballot ID from the owner's review")
    require(digest(path.read_bytes()) == key["manifest"], "manifest changed since review")
    page = (folder / "review.html").read_bytes()
    require(digest(page) == key["review"], "review changed")
    public, options, omitted, hashes, vote = prepare(path)
    public["ballot"] = ballot
    require(hashes == key["inputs"], "source or evidence changed since review")
    require(options[0][0]["id"] == key["baseline"] and vote == key["reviewer"], "record changed")
    current = {info["id"]: (info, payload) for info, payload in options}
    ordered = key["options"]
    require(len(ordered) == len(current) and key["omitted"] == omitted and
            all(current[entry["id"]][0] == entry for entry in ordered), "key changed")
    require(encode(public, [current[e["id"]] for e in ordered]) in page, "display order changed")
    numbers = {str(i): entry["id"] for i, entry in enumerate(ordered, 1)}
    if picks == ["none"]:
        ids = []
    else:
        require(all(p.isascii() and p.isdecimal() and str(int(p)) in numbers for p in picks),
                "pick a displayed number, a tie, or none")
        ids = [numbers[str(int(p))] for p in picks]
        require(len(set(ids)) == len(ids), "duplicate pick")
    chosen = continuation(current[ids[0]][0], hashes) if len(ids) == 1 else None
    result = dict(ballot=ballot, numbers=picks, picks=ids, why=why, review=key["review"],
                  continuation=chosen,
                  reviewer=vote, comparison=reveal(ordered, ids, vote))
    write(folder / "selection.json", result)
    print(json.dumps(result, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path, help="a new private directory, or the existing one for --pick")
    parser.add_argument("--ballot", help="ID from the presented comparison or copied feedback")
    parser.add_argument("--pick", nargs="+", help="owner's displayed number(s), or none")
    parser.add_argument("--why", default="", help="owner feedback, kept verbatim")
    args = parser.parse_args()
    path = args.manifest.resolve()
    try:
        if args.pick:
            record(path, args.output, args.ballot, args.pick, args.why)
        else:
            require(args.ballot is None and not args.why, "--ballot and --why require --pick")
            package(path, args.output)
    except (ValueError, OSError, KeyError, AttributeError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
