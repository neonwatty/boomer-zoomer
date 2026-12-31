#!/usr/bin/env python3
"""Validate one UX scorecard or compare an incumbent with a candidate."""

import argparse
import json
from pathlib import Path


CORE = "SCFKUT"
KEYS = tuple(f"{letter}{n}" for letter in CORE + "D" for n in range(1, 5))


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate criterion {key!r}")
        result[key] = value
    return result


def read_card(path):
    card = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    if not isinstance(card, dict):
        raise ValueError("expected a flat JSON object")
    if set(card) != set(KEYS):
        raise ValueError(f"missing {sorted(set(KEYS) - card.keys())}, "
                         f"unexpected {sorted(card.keys() - set(KEYS))}")
    for key, value in card.items():
        if type(value) is int and 0 <= value <= 2:
            continue
        if value not in ("?", "N/A"):
            raise ValueError(f'{key} must be an integer 0–2, "?" or "N/A"')
    return card


def subtotal(card, letter):
    values = [card[k] for k in KEYS if k[0] == letter and card[k] != "N/A"]
    earned = sum(values) if values and "?" not in values else None
    return {"earned": earned, "possible": 2 * len(values)}


def summarize(card):
    core = {letter: subtotal(card, letter) for letter in CORE}
    applicable = [p for p in core.values() if p["possible"]]
    percent = None
    if applicable and all(p["earned"] is not None for p in applicable):
        total = sum(p["earned"] / p["possible"] for p in applicable)
        percent = round(100 * total / len(applicable), 2)
    return {
        "core_percent": percent,
        "principles": core,
        "delight": subtotal(card, "D"),
        "missing_evidence": [k for k in KEYS if card[k] == "?"],
        "not_applicable": [k for k in KEYS if card[k] == "N/A"],
    }


def compare(before, after):
    changed_na = [k for k in KEYS if (before[k] == "N/A") != (after[k] == "N/A")]
    if changed_na:
        raise ValueError(f"N/A must match across versions for {changed_na}")
    changes = {"core": {"gains": {}, "declines": {}},
               "delight": {"gains": {}, "declines": {}}, "unresolved": []}
    for key in KEYS:
        a, b = before[key], after[key]
        if "?" in (a, b):
            changes["unresolved"].append(key)
        elif a != b:
            group = changes["delight" if key[0] == "D" else "core"]
            group["gains" if b > a else "declines"][key] = [a, b]
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("incumbent", type=Path)
    parser.add_argument("candidate", type=Path, nargs="?")
    args = parser.parse_args()
    try:
        first = read_card(args.incumbent)
        result = {"incumbent": summarize(first)}
        if args.candidate:
            second = read_card(args.candidate)
            result.update(candidate=summarize(second), changes=compare(first, second))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
