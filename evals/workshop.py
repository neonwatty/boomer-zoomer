"""Optional local browser evidence for the frozen workshop. Requires Playwright."""

import argparse
import json
import re
from pathlib import Path
from time import monotonic

from playwright.sync_api import sync_playwright


def start(browser, source, width=390, motion="no-preference"):
    page = browser.new_page(viewport={"width": width, "height": 844}, reduced_motion=motion)
    page.goto(source.resolve().as_uri())
    page.evaluate("localStorage.setItem('clay', '1')")
    page.reload()
    return page


def state(page):
    return int(page.evaluate("localStorage.getItem('clay')"))


def capture(page, folder, name, expected):
    text = page.locator("#counts").inner_text()
    if state(page) != expected or f"{expected} held" not in text:
        raise ValueError(f"{name}: storage or count mismatch, saw {text!r}")
    page.screenshot(path=folder / f"{name}.png")


def trace(browser, source, folder):
    folder.mkdir()
    page = start(browser, source)
    capture(page, folder, "start", 1)
    page.get_by_role("button", name="Hold places").click()
    capture(page, folder, "default", 2)
    page.close()
    page = start(browser, source)
    qty = page.get_by_role("spinbutton")
    qty.fill("4")
    qty.press("Enter")
    capture(page, folder, "invalid", 1)
    qty.fill("2")
    capture(page, folder, "entry", 1)
    qty.press("Enter")
    capture(page, folder, "held", 3)
    page.reload()
    capture(page, folder, "return", 3)
    page.get_by_text("Details", exact=True).click()
    capture(page, folder, "details", 3)
    page.get_by_role("button", name="Release all").click()
    capture(page, folder, "empty", 0)
    # A separate correction probe continues past cancellation to a smaller hold.
    qty.fill("2")
    capture(page, folder, "reenter", 0)
    qty.press("Enter")
    capture(page, folder, "reduced", 2)
    page.reload()
    capture(page, folder, "persisted", 2)
    page.close()
    for mode, width in (("no-preference", 390), ("reduce", 360)):
        page = start(browser, source, width, mode)
        # Sample every activation in the same event loop, including rapid reversal.
        samples = page.evaluate("""() => ['hold','release','hold'].map(id => {
          const start = performance.now();
          document.getElementById(id).click();
          const bars = Array.from(document.querySelectorAll('#capacity span'));
          return {id, count: document.getElementById('counts').innerText,
                  colors: bars.map(b => getComputedStyle(b).backgroundColor),
                  ms: performance.now()-start, animations: document.getAnimations().length};
        })""")
        (folder / f"{mode}.json").write_text(json.dumps(samples, indent=2), encoding="utf-8")
        capture(page, folder, mode, 1)
        page.close()


def release(browser, source):
    page = start(browser, source)
    try:
        button = page.get_by_role("button", name=re.compile(r"^(Clear holds|Release all)$"))
        if not button.count():
            return "unavailable"
        button.click()
        page.reload()
        return "released" if state(page) == 0 else "unchanged"
    finally:
        page.close()


def playback(browser, source, folder):
    """Record visible checkpoints with an upper bound on time to a rendered result."""
    folder.mkdir()
    for mode in ("no-preference", "reduce"):
        page = start(browser, source, 390, mode)
        field = page.get_by_role("spinbutton")
        log = []
        for _ in range(4):
            page.keyboard.press("Tab")
            log.append(page.evaluate("document.activeElement.id || document.activeElement.tagName"))
        page.reload()
        for i, action in enumerate(("hold", "reset", "4", "Enter", "2", "Enter", "reload",
                                    "release", "hold", "release", "hold")):
            if i < 7:
                page.wait_for_timeout(350)
            start_time = monotonic()
            if action.isdigit():
                field.fill(action)
            elif action == "Enter":
                field.press("Enter")
            elif action == "reset":
                page.evaluate("localStorage.setItem('clay', '1')")
                page.reload()
            elif action == "reload":
                page.reload()
            else:
                box = page.locator("#" + action).bounding_box()
                page.mouse.click(box["x"] + 20, box["y"] + 20)
            shot = folder / f"{mode}-{i:02}.png"
            page.screenshot(path=shot)
            log.append(dict(frame=shot.stem, action=action, ms=round(1000 * (monotonic() - start_time)),
                            focus=page.evaluate("document.activeElement.id || document.activeElement.tagName"),
                            count=state(page)))
        (folder / f"{mode}.json").write_text(json.dumps(log, indent=2), encoding="utf-8")
        page.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--channel", help="Use an installed browser, e.g. chrome")
    args = parser.parse_args()
    out = args.folder / "evidence"
    out.mkdir()
    with sync_playwright() as runner:
        browser = runner.chromium.launch(channel=args.channel)
        for name in ("plain", "preview"):
            trace(browser, args.folder / f"{name}.html", out / name)
            playback(browser, args.folder / f"{name}.html", out / name / "playback")
        outcomes = {k: release(browser, args.folder / f"{k}.html") for k in
                    ("plain", "preview", "renamed", "lost")}
        result = {"browser": browser.version, "release": outcomes}
        (out / "controls.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(browser.version, outcomes)
        browser.close()
    if outcomes != dict(plain="released", preview="released", renamed="released", lost="unavailable"):
        raise SystemExit("Unexpected control state. Inspect the interface before interpreting results.")


if __name__ == "__main__":
    main()
