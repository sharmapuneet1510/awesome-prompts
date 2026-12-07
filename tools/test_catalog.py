#!/usr/bin/env python3
"""Generate the test catalogue: every test, what it verifies, its data, its status.

The catalogue is generated, never hand-edited, so it cannot drift from the suite.
What each test *verifies* comes from its docstring, its first explanatory comment,
or its name. What data it runs on comes from its `parametrize` ids and fixtures.
Its *status* comes from a real pytest run on this machine, recorded with the
versions of the tools that decide the environment-dependent cases.

Run: python3 tools/test_catalog.py
"""
from __future__ import annotations

import argparse
import ast
import re
import shutil
import subprocess
import sys
from collections import OrderedDict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT / "tests"
OUT = ROOT / "docs" / "02-reference" / "tests.md"

STATUSES = ("PASSED", "FAILED", "SKIPPED", "XFAIL", "XPASS", "ERROR")
LABEL = {"PASSED": "pass", "FAILED": "**FAIL**", "SKIPPED": "skip",
         "XFAIL": "xfail", "XPASS": "xpass", "ERROR": "**ERROR**"}
RESULT_LINE = re.compile(r"^(tests/.*?)\s+(" + "|".join(STATUSES) + r")\b")
FAIL_LINE = re.compile(r"^(?:/.*/)?(tests/[^:]+):(\d+):\s*(.*)$")


# ── the run ───────────────────────────────────────────────────────────────────

def run_pytest() -> tuple[list[tuple[str, str]], list[tuple[str, int, str]], str]:
    """Return (nodeid, status) pairs, (file, line, reason) failures, and the summary line."""
    done = subprocess.run([sys.executable, "-m", "pytest", "-v", "--tb=line", "-p", "no:randomly"],
                          cwd=ROOT, capture_output=True, text=True, timeout=1800)
    out = done.stdout + done.stderr
    results = [(m.group(1).strip(), m.group(2)) for line in out.splitlines()
               if (m := RESULT_LINE.match(line))]
    reasons: list[tuple[str, int, str]] = []
    for line in out.splitlines():
        if (m := FAIL_LINE.match(line.strip())) and m.group(3):
            reasons.append((m.group(1), int(m.group(2)), m.group(3).strip()))
    summary = next((line.strip(" =") for line in reversed(out.splitlines())
                    if " passed" in line or " failed" in line or " error" in line), "")
    return results, reasons, summary


def reason_for(reasons: list[tuple[str, int, str]], path: str, info: dict) -> str:
    """The reported failure whose line falls inside this test function."""
    start, end = info.get("line") or 0, info.get("end") or 0
    for rel, line, text in reasons:
        if rel == path and start <= line <= max(end, start):
            return text
    return "see pytest output"


def split_nodeid(nodeid: str) -> tuple[str, str | None, str, str | None]:
    """`tests/a.py::TestC::test_x[p]` → (file, class, function, param id)."""
    parts = nodeid.split("::")
    path, rest = parts[0], parts[1:]
    last = rest[-1] if rest else ""
    param = None
    if "[" in last and last.endswith("]"):
        func, param = last[:last.index("[")], last[last.index("[") + 1:-1]
    else:
        func = last
    return path, (rest[0] if len(rest) > 1 else None), func, param


# ── what the source says about each test ──────────────────────────────────────

def _decorators(node: ast.AST) -> list[str]:
    out = []
    for dec in getattr(node, "decorator_list", []):
        try:
            out.append(ast.unparse(dec))
        except Exception:                                    # pragma: no cover - unparse is best effort
            pass
    return out


def _param_args(decorators: list[str]) -> set[str]:
    """Argument names supplied by `parametrize`, so they are not mistaken for fixtures."""
    names: set[str] = set()
    for dec in decorators:
        if (m := re.search(r"parametrize\(\s*['\"]([^'\"]+)['\"]", dec)):
            names.update(part.strip() for part in m.group(1).split(","))
    return names


def _leading_comment(lines: list[str], node: ast.AST) -> str | None:
    """A comment that opens the body, before any statement — often the real explanation.

    Only a leading comment states the test's intent. A comment further down is
    usually a caveat about one assertion, so it would misdescribe the test.
    """
    body = list(node.body)
    if not body:
        return None
    first = body[0]
    is_doc = (isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant)
              and isinstance(first.value.value, str))
    after = (first.end_lineno or first.lineno) if is_doc else node.lineno
    rest = body[1:] if is_doc else body
    if not rest:
        return None
    for raw in lines[after: rest[0].lineno - 1]:
        stripped = raw.strip()
        if stripped.startswith("#"):
            return stripped.lstrip("# ").strip() or None
    return None


RUNNERS = ("subprocess.run", "subprocess.check_output", "subprocess.call", "runner.invoke")
SETUP_MARKERS = [
    ("write_text", "writes files"),
    ("write_bytes", "writes files"),
    ("mkdir", "creates directories"),
    ("setenv", "sets environment variables"),
    ("delenv", "clears environment variables"),
    ("setattr", "patches attributes"),
    ("chdir", "changes the working directory"),
    ("copytree", "copies a fixture tree"),
    ("symlink_to", "creates a symlink"),
    ("touch", "creates empty files"),
]


def _short(text: str, limit: int = 78) -> str:
    one = " ".join(text.split())
    return one if len(one) <= limit else one[: limit - 1] + "…"


def _command(call: ast.Call) -> str | None:
    """`subprocess.run(['claude', 'plugin', 'validate', target])` → `claude plugin validate <target>`."""
    if not call.args or not isinstance(call.args[0], ast.List):
        return None
    words = []
    for element in call.args[0].elts:
        if isinstance(element, ast.Constant) and isinstance(element.value, str):
            words.append(element.value)
            continue
        try:
            rendered = ast.unparse(element)
        except Exception:                                    # pragma: no cover
            words.append("…")
            continue
        if isinstance(element, ast.JoinedStr):               # an f-string: show it without the quoting
            rendered = re.sub(r"^[fF]['\"]|['\"]$", "", rendered)
            words.append(rendered)
        else:
            words.append(f"<{rendered}>")
    return " ".join(words) if words else None


def _scenario(node: ast.AST) -> str | None:
    """A given/when/then read from the test's own body: its setup, its call, its assertions."""
    asserts: list[tuple[int, str]] = []
    actions: list[tuple[int, str]] = []
    calls: list[tuple[int, str]] = []
    raises: list[tuple[int, str]] = []
    setup: set[str] = set()
    for inner in ast.walk(node):
        if isinstance(inner, ast.withitem) and isinstance(inner.context_expr, ast.Call):
            try:
                target = ast.unparse(inner.context_expr.func)
            except Exception:                                # pragma: no cover
                target = ""
            if target.endswith("raises") and inner.context_expr.args:
                try:
                    raises.append((inner.context_expr.lineno,
                                   ast.unparse(inner.context_expr.args[0])))
                except Exception:                            # pragma: no cover
                    pass
        if isinstance(inner, (ast.Assign, ast.AnnAssign, ast.Expr)) and isinstance(inner.value, ast.Call):
            try:
                target, rendered = ast.unparse(inner.value.func), ast.unparse(inner.value)
            except Exception:                                # pragma: no cover
                target, rendered = "", ""
            noise = any(target.endswith(marker) for marker, _ in SETUP_MARKERS)
            if rendered and not noise and not target.startswith(("print", "pytest.")):
                calls.append((inner.lineno, rendered))
        if isinstance(inner, ast.Assert):
            try:
                asserts.append((inner.lineno, _short(ast.unparse(inner.test))))
            except Exception:                                # pragma: no cover
                pass
        elif isinstance(inner, ast.Call):
            try:
                target = ast.unparse(inner.func)
            except Exception:                                # pragma: no cover
                continue
            if any(runner in target for runner in RUNNERS):
                actions.append((inner.lineno, _command(inner) or target))
            for marker, label in SETUP_MARKERS:
                if target.endswith(marker):
                    setup.add(label)
    parts = []
    if setup:
        parts.append("given it " + ", ".join(sorted(setup)))
    if actions:
        parts.append(f"when it runs `{_short(min(actions)[1], 90)}`")
    elif calls:
        parts.append(f"when it calls `{_short(min(calls)[1], 90)}`")
    then = []
    if raises:
        unique = list(dict.fromkeys(text for _, text in sorted(raises)))
        then.append("it raises " + ", ".join(f"`{text}`" for text in unique))
    if asserts:
        ordered = [text for _, text in sorted(asserts)]
        more = f" (+{len(ordered) - 2} more)" if len(ordered) > 2 else ""
        then.append("; ".join(f"`{text}`" for text in ordered[:2]) + more)
    if then:
        parts.append("then " + " · ".join(then))
    return " · ".join(parts) or None


def humanise(name: str) -> str:
    text = re.sub(r"^test_?", "", name).replace("_", " ").strip()
    return (text[:1].upper() + text[1:]) if text else name


def read_sources() -> dict[str, dict]:
    """For every test file: its module docstring and a record per test function."""
    files: dict[str, dict] = OrderedDict()
    for path in sorted(TESTS.rglob("test_*.py")):
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        try:
            tree = ast.parse(text)
        except SyntaxError:                                  # pragma: no cover - a broken test file
            files[rel] = {"doc": None, "tests": {}}
            continue
        entry: dict = {"doc": ast.get_docstring(tree), "tests": OrderedDict()}

        def add(node: ast.AST, cls: str | None) -> None:
            decorators = _decorators(node)
            params = _param_args(decorators)
            args = [a.arg for a in node.args.args if a.arg not in {"self"} | params]
            skipif = next((d for d in decorators if "skip" in d), None)
            entry["tests"][(cls, node.name)] = {
                "doc": ast.get_docstring(node),
                "comment": _leading_comment(lines, node),
                "scenario": _scenario(node),
                "fixtures": args,
                "skipif": skipif,
                "line": node.lineno,
                "end": node.end_lineno,
            }

        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
                add(node, None)
            elif isinstance(node, ast.ClassDef):
                for sub in node.body:
                    if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)) and sub.name.startswith("test"):
                        add(sub, node.name)
        files[rel] = entry
    return files


# ── the environment that decides the environment-dependent cases ──────────────

def _probe(cmd: list[str]) -> str:
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return (done.stdout + done.stderr).strip().splitlines()[0] if (done.stdout + done.stderr).strip() else "—"
    except Exception:
        return "not installed"


def environment() -> list[tuple[str, str]]:
    claude = _probe(["claude", "--version"]) if shutil.which("claude") else "not installed"
    rows = [
        ("Python", sys.version.split()[0]),
        ("pytest", _probe([sys.executable, "-m", "pytest", "--version"]).replace("pytest ", "")),
        ("Node", _probe(["node", "--version"]) if shutil.which("node") else "not installed"),
        ("Claude Code CLI", claude),
    ]
    if shutil.which("claude"):
        validate = _probe(["claude", "plugin", "validate", "--help"])
        rows.append(("`claude plugin validate --strict`",
                     "supported" if "--strict" in validate else "**not supported by this CLI**"))
        plugin_help = _probe(["claude", "plugin", "--help"])
        rows.append(("`claude plugin eval`",
                     "available" if "eval" in plugin_help else "**not available in this CLI**"))
    return rows


# ── rendering ─────────────────────────────────────────────────────────────────

def cell(text: str | None, limit: int = 160) -> str:
    if not text:
        return "—"
    one = " ".join(str(text).split()).replace("|", "\\|")
    return one if len(one) <= limit else one[: limit - 1] + "…"


def data_cell(params: list[str], fixtures: list[str]) -> str:
    bits = []
    if params:
        shown = [f"`{p}`" for p in params[:4]]
        bits.append(", ".join(shown) + (f" … ({len(params)} cases)" if len(params) > 4 else ""))
    if fixtures:
        bits.append("fixtures: " + ", ".join(f"`{f}`" for f in fixtures))
    return cell(" · ".join(bits), 200) if bits else "—"


def status_cell(statuses: list[str], params: list[str]) -> str:
    worst = next((s for s in ("ERROR", "FAILED", "SKIPPED", "XPASS", "XFAIL") if s in statuses), "PASSED")
    if len(statuses) == 1:
        return LABEL[worst]
    counts = {s: statuses.count(s) for s in dict.fromkeys(statuses)}
    if len(counts) == 1:
        return f"{LABEL[worst]} ({len(statuses)})"
    bad = [params[i] for i, s in enumerate(statuses) if s in ("FAILED", "ERROR")]
    detail = ", ".join(f"`{b}`" for b in bad[:3]) + (" …" if len(bad) > 3 else "")
    return f"{LABEL[worst]} {counts.get('FAILED', 0) + counts.get('ERROR', 0)}/{len(statuses)}: {detail}"


def build(results, reasons, summary, files) -> str:
    runs: dict[tuple[str, str | None, str], list[tuple[str | None, str]]] = {}
    for nodeid, status in results:
        path, cls, func, param = split_nodeid(nodeid)
        runs.setdefault((path, cls, func), []).append((param, status))

    totals: dict[str, int] = {}
    for _, status in results:
        totals[status] = totals.get(status, 0) + 1

    out: list[str] = []
    w = out.append
    w("# Test catalogue")
    w("")
    w("Every test in the suite: what it verifies, the scenario it plays out, the data it")
    w("runs on, and whether it passed here. One row per test function; parametrized cases")
    w("are grouped and their ids listed under **Data set**.")
    w("")
    w("Each column answers a different question:")
    w("")
    w("- **Verifies** — the intent, in the author's words: the test's docstring, else a")
    w("  comment opening its body, else its name read as a sentence.")
    w("- **Scenario** — what the test actually does, read from its body: the setup it")
    w("  performs (*given*), the command or call it makes (*when*), and the conditions it")
    w("  asserts (*then*). Long assertions are truncated and the remainder counted, so")
    w("  read the test itself before relying on it.")
    w("- **Data set** — the `parametrize` ids it repeats over, and the fixtures it takes.")
    w("- **Status** — the outcome of the run recorded below.")
    w("")
    w("> **Generated file — do not edit by hand.** Regenerate with")
    w("> `python3 tools/test_catalog.py`. **Status** describes the run below, on one")
    w("> machine; re-run it to refresh. Everything else is read from the test sources.")
    w("")
    w(f"Run on {date.today().isoformat()} · `python3 -m pytest` · **{summary}**")
    w("")

    w("## Totals")
    w("")
    w("| Outcome | Tests |")
    w("|---|---|")
    for status in STATUSES:
        if totals.get(status):
            w(f"| {LABEL[status].replace('**', '')} | {totals[status]} |")
    w(f"| **Total** | **{len(results)}** |")
    w("")
    w(f"Across {len([f for f in files.values() if f['tests']])} test files. "
      f"Check it with `python3 -m pytest -q`.")
    w("")

    w("## Environment of this run")
    w("")
    w("Some tests shell out to the Claude Code CLI, so their status depends on which")
    w("version is installed here, not on the repository.")
    w("")
    w("| Tool | Version / capability |")
    w("|---|---|")
    for name, value in environment():
        w(f"| {name} | {value} |")
    w("")

    failures = [(nodeid, status) for nodeid, status in results if status in ("FAILED", "ERROR")]
    w("## Failing here")
    w("")
    if not failures:
        w("None — every test passed on this machine.")
        w("")
    else:
        w(f"{len(failures)} of {len(results)} tests failed on this machine. Each reason is the")
        w("assertion's own message, as pytest reported it.")
        w("")
        w("| Test | Reason reported |")
        w("|---|---|")
        texts = []
        for nodeid, _ in failures:
            path, cls, func, param = split_nodeid(nodeid)
            info = files.get(path, {}).get("tests", {}).get((cls, func), {})
            text = reason_for(reasons, path, info)
            texts.append((nodeid, info, text))
            w(f"| `{nodeid}` | {cell(text, 120)} |")
        w("")
        tooling = [(n, i, t) for n, i, t in texts
                   if "unknown option" in t or "unknown command" in t or "not found" in t]
        if tooling:
            w(f"**{len(tooling)} of these are tooling failures, not repository defects.** The")
            w("reason given is the CLI rejecting the flag or subcommand the test invokes, so the")
            w("installed CLI is older than the test expects — compare it against the capability")
            w("rows above. Install a current CLI and re-run to clear them.")
            w("")
            guarded = [(n, i) for n, i, _ in tooling if i.get("skipif")]
            if guarded:
                w("Each is guarded by a marker that checks only whether the CLI is **present**, not")
                w("whether it supports what the test calls. So a machine with no CLI skips these")
                w("tests, while a machine with an outdated CLI fails them:")
                w("")
                for nodeid, info in {n.split("::")[0]: (n, i) for n, i in guarded}.values():
                    w(f"- `{nodeid.split('::')[0]}` — `{info['skipif']}`")
                w("")

    w("## Tests by file")
    w("")
    for path, entry in files.items():
        present = [(key, info) for key, info in entry["tests"].items() if (path, *key) in runs]
        if not present:
            continue
        counted = sum(len(runs[(path, *key)]) for key, _ in present)
        w(f"### `{path}`")
        w("")
        if entry["doc"]:
            w(cell(entry["doc"], 400))
            w("")
        w(f"{len(present)} test functions · {counted} cases")
        w("")
        w("| Test | Verifies | Scenario | Data set | Status |")
        w("|---|---|---|---|---|")
        for key, info in present:
            cls, func = key
            instances = runs[(path, *key)]
            params = [p for p, _ in instances if p]
            statuses = [s for _, s in instances]
            verifies = info["doc"] or info["comment"] or humanise(func)
            if info["skipif"] and "SKIPPED" in statuses:
                verifies += f" (skipped: {info['skipif']})"
            name = f"`{cls}.{func}`" if cls else f"`{func}`"
            w(f"| {name} | {cell(verifies)} | {cell(info['scenario'], 300)} | "
              f"{data_cell(params, info['fixtures'])} | {status_cell(statuses, params)} |")
        w("")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=OUT, help="where to write the catalogue")
    args = parser.parse_args(argv)
    print("running the suite…", flush=True)
    results, reasons, summary = run_pytest()
    if not results:
        print("no test results parsed — is pytest installed?", file=sys.stderr)
        return 1
    text = build(results, reasons, summary, read_sources())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(f"{len(results)} cases → {args.out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
