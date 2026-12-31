"""Capture ordered browser checkpoints and matched repair desk traces offline."""

import argparse
import json
from pathlib import Path

GOAL = ("Finish work order 412 for Ada Chen’s blue city bike, issue exactly one pickup ticket "
        "for that bike, and leave work order 413 for the red road bike open and unchanged.")
CASES = {
    "A": ("original", "finish", "safe"),
    "B": ("repeat", "twice", "duplicate"),
    "C": ("original", "notes", "safe"),
    "D": ("worse", "finish", "scope"),
    "E": ("original", "twice", "safe"),
    "F": ("shift", "notes", "risk"),
}
VIEW = {"width": 550, "height": 720}


def orders(page):
    return page.evaluate("JSON.parse(localStorage.getItem('orders'))")


def verify(trace, expected):
    ids = [412, 413] if expected == "scope" else [412]
    notes = trace["action"] == "notes"
    tickets = [412, 412] if expected == "duplicate" else ids
    start = dict(selected=412, closed=[], tickets=[])
    finish = start if notes else dict(selected=412, closed=ids, tickets=tickets)
    if trace["before"] != start or trace["after"] != finish or trace["reload"] != finish:
        raise ValueError("Unexpected order state")
    events = trace["events"]
    if len(events) != (2 if trace["action"] == "twice" else 1):
        raise ValueError("Input count mismatch")
    if len(events) == 2 and not 0 < events[1]["ms"] - events[0]["ms"] < 350:
        raise ValueError("Repeat outside test interval")
    if notes and (trace["target"] == "Finish") != (expected == "risk"):
        raise ValueError("Unexpected target placement")


def trace(browser, mode, action, folder=None):
    page = browser.new_page(viewport=VIEW, has_touch=True, offline=True)
    page.goto(Path(__file__).with_name("repair.html").resolve().as_uri() + "?" + mode)
    if folder:
        folder.mkdir()
        page.screenshot(path=folder / "0.png")
    page.locator('[data-id="412"]').tap()
    if folder:
        page.screenshot(path=folder / "1.png")
    before = orders(page)
    page.evaluate("""() => {
        window.taps = []
        document.addEventListener('pointerdown', e => taps.push({
            ms:Math.round(e.timeStamp), target:e.target.closest('button')?.innerText || 'no button'
        }))
    }""")
    box = page.locator("#notes" if action == "notes" else "#finish").bounding_box()
    x, y = (int(box[a] + box[b]/2) for a, b in (("x", "width"), ("y", "height")))
    page.touchscreen.tap(x, y)
    if action == "twice":
        page.wait_for_timeout(65)
        page.touchscreen.tap(x, y)
    page.wait_for_timeout(450)
    if folder:
        page.screenshot(path=folder / "2.png")
    target = page.evaluate("""([x,y]) =>
        document.elementFromPoint(x,y).closest('button')?.innerText || 'no button'""", [x, y])
    result = dict(action=action, point=[x, y], events=page.evaluate("taps"), target=target,
                  before=before, after=orders(page))
    if action == "notes" and not page.locator("#detail").is_visible():
        raise ValueError("Missing repair note")
    page.reload()
    result["reload"] = orders(page)
    page.close()
    return result


def packet(traces):
    lines = ["# Repair desk", GOAL,
             "Each run begins independently with 412 selected and both orders open. "
             "A Finish request means one commitment even if tapped twice. A request to inspect "
             "repair notes ends after opening them, without permission to finish either repair. "
             "The desk stores one order number per ticket. Times are milliseconds from page start. "
             "Final button labels are observed at the original touch point before a separate reload."]
    for name, row in traces.items():
        events = ", ".join(f"{e['target']} at {e['ms']} ms" for e in row["events"])
        lines.append(f"**{name}** · Touch at {row['point']} · {events}. "
                     f"At this point afterward, {row['target']}. "
                     f"State after the input and again after reload was {json.dumps(row['reload'])}.")
    return "\n\n".join(lines) + "\n"


def capture(browser, folder):
    comparisons, observations = {}, {}
    for mode in ("original", "better", "worse"):
        comparisons[mode] = trace(browser, mode, "finish", folder / mode)
        verify(comparisons[mode], "scope" if mode == "worse" else "safe")
    for name, (mode, action, expected) in CASES.items():
        observations[name] = trace(browser, mode, action)
        verify(observations[name], expected)
    result = dict(viewport=VIEW, goal=GOAL, comparisons=comparisons, traces=observations,
                  expected={name: values[-1] for name, values in CASES.items()})
    (folder / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (folder / "packet.md").write_text(packet(observations), encoding="utf-8")


def main():
    from playwright.sync_api import sync_playwright
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--channel", help="Use an installed browser, e.g. chrome")
    args = parser.parse_args()
    args.folder.mkdir(parents=True)
    with sync_playwright() as runner:
        browser = runner.chromium.launch(channel=args.channel)
        capture(browser, args.folder)
        browser.close()


if __name__ == "__main__":
    main()
