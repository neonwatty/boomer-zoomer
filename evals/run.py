"""Run fixed controls against a Git revision without switching the working tree."""

import argparse
import json
import subprocess
import tarfile
from pathlib import Path
from tempfile import TemporaryDirectory

import gates

ROOT = Path(__file__).resolve().parents[1]
SKILL = "plugins/boomer-zoomer/skills/refine-ux"
FIXTURE = "123c321caf94b75785a9f43b34845cbba3597459"  # workshop/followup.html at v0.3.0


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def variants():
    # Keep the fixture fixed when changing the implementation under test.
    source = git("cat-file", "blob", FIXTURE).decode()
    line = next(s for s in source.splitlines() if s.startswith(" preview.textContent=problem()||"))
    return {
        "preview": source,
        "plain": source.replace(line, " preview.textContent=problem();"),
        "renamed": source.replace(">Release all</button>", ">Clear holds</button>"),
        "lost": source.replace('id="release">', 'id="release" hidden>'),
    }


def measure(ref, output):
    revision = git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
    archive = output / "skill.tar"
    git("archive", "-o", str(archive), revision + ":" + SKILL)
    with tarfile.open(archive) as files:
        files.extractall(output / "skill", filter="data")
    archive.unlink()
    for key, html in variants().items():
        (output / f"{key}.html").write_text(html, encoding="utf-8")
    rows = gates.run(output / "skill")
    decisions = gates.run(output / "skill", "ties")
    predictions = gates.run(output / "skill", "predictions")
    result = {"revision": revision, "fixture": FIXTURE, "controls": rows,
              "tie_decisions": decisions, "predictions": predictions}
    (output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(revision)
    for row in rows + decisions + predictions:
        match = row["expected"] == row["observed"]
        print("OK" if match else "MISS", row["id"], row["expected"], row["observed"], row["detail"])
    if any(r["expected"] == "accept" and r["observed"] != "accept" for r in rows):
        print("INVALID: a positive control failed. Check record compatibility before comparing results.")
        return 2
    if not predictions:
        print("SKIP prediction evidence (this revision lacks --require-trials)")
    return int(any(r["expected"] != r["observed"] for r in rows + decisions + predictions))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="v0.3.0", help="Trusted local Git ref to run")
    parser.add_argument("--out", type=Path, help="Keep private inputs and results in a new directory")
    args = parser.parse_args()
    if args.out:
        output = args.out.resolve()
        if output == ROOT or ROOT in output.parents:
            parser.error("Choose a private output directory outside the repository")
        output.mkdir(parents=True)
        return measure(args.ref, output)
    with TemporaryDirectory() as folder:
        return measure(args.ref, Path(folder))


if __name__ == "__main__":
    raise SystemExit(main())
