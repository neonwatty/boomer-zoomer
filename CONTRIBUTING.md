# Working on Boomer Zoomer

From a fresh clone, install the development tools and enable the two native hooks for this checkout. Use Python 3.12 to match CI. The installed plugin still uses only the Python standard library.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
git config --local core.hooksPath .githooks
.venv/bin/python tools/check.py HEAD
```

Work on a branch. Stage the files you want to commit. Run `.venv/bin/python tools/check.py` to check the staged snapshot manually. The hooks never format, stage or delete your work.

| When | What runs |
| --- | --- |
| Pre-commit | Check the staged tree, including partially staged files. |
| Pre-push | Check each outgoing tip. Send changes to `main` via a pull request. |
| GitHub Actions | Check the proposed merge on every pull request to `main` and verify `main` after merging. |

The required **Repository checks** job must pass on an up-to-date branch. No approving review is required. The rule also applies to administrators. Git hooks are local conveniences. GitHub enforces the merge requirement.

## Checks

- Ruff lints Python, Vulture flags unused code, Oxlint checks the viewer and repair fixture JavaScript and ShellCheck checks the hooks. Confirm a finding is genuinely unused before removing it. Check dynamic callers and add a regression test when behavior is at risk.
- Keep Python and JavaScript files and the two hooks within 300 lines. Keep Python and JavaScript functions within 80 lines. The offline viewer combines markup, CSS and JavaScript in one file with a 700-line limit. Its outer scope wrapper is excluded from the function limit. Historical HTML examples stay as recorded.
- Run the full unittest suite. For a quick local test while editing, use `python3 -m unittest discover -s tests` on the working copy.
- Keep [evaluator calibration](evals/calibration.md) separate. Every commit should be checkable offline once the tools are installed. Agent judgments and private projects stay outside CI.
