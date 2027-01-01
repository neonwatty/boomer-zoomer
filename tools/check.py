"""Check the staged tree, or an explicit Git revision, in a disposable directory."""

import ast
import os
import subprocess
import sys
import tarfile
from pathlib import Path
from tempfile import TemporaryDirectory


def check_sizes(files, viewer):
    for path in files:
        source = path.read_text(encoding="utf-8")
        limit = 700 if path == viewer else 300
        if len(source.splitlines()) > limit:
            sys.exit(f"{path} exceeds {limit} lines")
        if path.suffix == ".py":
            for node in ast.walk(ast.parse(source, filename=str(path))):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if node.end_lineno - node.lineno + 1 > 80:
                        sys.exit(f"{path}:{node.lineno} {node.name} exceeds 80 lines")


def check():
    viewer = Path("plugins/boomer-zoomer/skills/refine-ux/assets/review.html")
    hooks = [Path(".githooks/pre-commit"), Path(".githooks/pre-push")]
    for hook in hooks:
        if not os.access(hook, os.X_OK):
            sys.exit(f"{hook} must be executable")
    scripts = list(Path(".").rglob("*.js"))
    pages = [viewer, viewer.with_name("choices.html"), Path("evals/repair.html")]
    check_sizes([*Path(".").rglob("*.py"), *scripts, *hooks, *pages], viewer)
    subprocess.run(["ruff", "check", "."], check=True)
    subprocess.run(["vulture", "."], check=True)
    subprocess.run(["shellcheck", *hooks], check=True)

    # Lint executable scripts separately from embedded JSON.
    with TemporaryDirectory() as folder:
        for page in pages:
            html = page.read_text(encoding="utf-8")
            script, closing, _ = html.partition("<script>")[2].partition("</script>")
            if html.count("<script>") != 1 or not closing or not script.strip():
                sys.exit(f"{page} must contain one inline script")
            js = Path(folder) / f"{page.stem}.js"
            js.write_text(script, encoding="utf-8")
            scripts.append(js)
        subprocess.run(["oxlint", "-c", ".oxlintrc.json", "--deny-warnings", *scripts], check=True)
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], check=True)


def check_snapshot():
    tree = sys.argv[1] if len(sys.argv) > 1 else subprocess.check_output(
        ["git", "write-tree"], text=True
    ).strip()
    print(f"Checking {tree[:12]}", flush=True)
    os.environ["PATH"] = os.path.dirname(sys.executable) + os.pathsep + os.environ["PATH"]
    with TemporaryDirectory() as folder:
        archive = Path(folder) / "snapshot.tar"
        subprocess.run(["git", "archive", "-o", archive, tree], check=True)
        tree_dir = Path(folder) / "tree"
        with tarfile.open(archive) as snapshot:
            snapshot.extractall(tree_dir, filter="data")
        # Use the snapshot's own checks even when pushing a different branch.
        subprocess.run([sys.executable, "tools/check.py", "--extracted"], cwd=tree_dir, check=True)


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["--extracted"]:
            check()
        else:
            check_snapshot()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
