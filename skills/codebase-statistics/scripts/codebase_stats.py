#!/usr/bin/env python3
"""Generate repository code, docs, test, test-case, and coverage metrics."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


SOURCE_EXTENSIONS = {
    ".c",
    ".cc",
    ".clj",
    ".cpp",
    ".cs",
    ".css",
    ".dart",
    ".go",
    ".h",
    ".hpp",
    ".java",
    ".js",
    ".jsx",
    ".kt",
    ".lua",
    ".mjs",
    ".mm",
    ".php",
    ".py",
    ".rb",
    ".rs",
    ".scss",
    ".sh",
    ".svelte",
    ".swift",
    ".ts",
    ".tsx",
    ".vue",
}

DOC_EXTENSIONS = {".adoc", ".md", ".mdx", ".rst", ".txt"}
CONFIG_EXTENSIONS = {".json", ".toml", ".xml", ".yaml", ".yml"}
LOCKFILE_NAMES = {
    "bun.lockb",
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
}
EXCLUDED_DIRS = {
    ".cache",
    ".git",
    ".next",
    ".nuxt",
    ".turbo",
    ".vercel",
    "build",
    "coverage",
    "dist",
    "logs",
    "node_modules",
    "out",
    "target",
    "tmp",
    "vendor",
}

TEST_PATH_MARKERS = {
    "__tests__",
    "__test__",
    "spec",
    "test",
    "tests",
    "testing",
}
E2E_MARKERS = {"acceptance", "cypress", "e2e", "playwright"}
INTEGRATION_MARKERS = {"api", "contract", "int", "integration", "integrations"}

JS_TEST_CASE_RE = re.compile(r"^\s*(?:it|test)(?:\.(?:only|skip|each))?\s*\(")
JS_SUITE_RE = re.compile(r"^\s*describe(?:\.(?:only|skip|each))?\s*\(")
PY_TEST_CASE_RE = re.compile(r"^\s*def\s+test_[A-Za-z0-9_]+\s*\(")
GO_TEST_CASE_RE = re.compile(r"^\s*func\s+Test[A-Za-z0-9_]*\s*\(")
RUST_TEST_ATTR_RE = re.compile(r"^\s*#\s*\[\s*test\s*\]")


def run_git_file_list(root: Path) -> list[Path] | None:
    try:
        subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--is-inside-work-tree"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-co", "--exclude-standard"],
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return [root / line for line in result.stdout.splitlines() if line]


def walk_file_list(root: Path) -> list[Path]:
    files: list[Path] = []
    for current_root, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDED_DIRS]
        for filename in filenames:
            files.append(Path(current_root) / filename)
    return files


def should_skip(path: Path, root: Path) -> bool:
    try:
        rel = path.relative_to(root)
    except ValueError:
        return True
    parts = set(rel.parts[:-1])
    if parts & EXCLUDED_DIRS:
        return True
    if path.name in LOCKFILE_NAMES:
        return True
    if path.name.startswith(".DS_Store"):
        return True
    return not path.is_file()


def read_text_lines(path: Path) -> list[str] | None:
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if b"\0" in data[:4096]:
        return None
    try:
        return data.decode("utf-8").splitlines()
    except UnicodeDecodeError:
        try:
            return data.decode("latin-1").splitlines()
        except UnicodeDecodeError:
            return None


def module_name(path: Path, root: Path, module_depth: int) -> str:
    rel = path.relative_to(root)
    parts = rel.parts
    if not parts:
        return "."
    top = parts[0]
    if top in {"apps", "packages", "services"} and len(parts) >= 2:
        return "/".join(parts[: min(len(parts), max(2, module_depth))])
    return "/".join(parts[: min(len(parts), max(1, module_depth - 1))])


def normalized_parts(path: Path, root: Path) -> list[str]:
    return [part.lower() for part in path.relative_to(root).parts]


def is_doc_file(path: Path, root: Path) -> bool:
    parts = normalized_parts(path, root)
    return path.suffix.lower() in DOC_EXTENSIONS or parts[0] in {"docs", "doc"}


def is_test_file(path: Path, root: Path) -> bool:
    parts = normalized_parts(path, root)
    stem = path.stem.lower()
    suffixes = "".join(path.suffixes).lower()
    if any(part in TEST_PATH_MARKERS or part in E2E_MARKERS for part in parts[:-1]):
        return path.suffix.lower() in SOURCE_EXTENSIONS | CONFIG_EXTENSIONS | DOC_EXTENSIONS
    return (
        ".test." in path.name.lower()
        or ".spec." in path.name.lower()
        or stem.endswith("_test")
        or suffixes.endswith("_test.go")
    )


def is_source_file(path: Path, root: Path) -> bool:
    if is_doc_file(path, root) or is_test_file(path, root):
        return False
    return path.suffix.lower() in SOURCE_EXTENSIONS


def is_config_file(path: Path, root: Path) -> bool:
    if is_doc_file(path, root) or is_test_file(path, root) or is_source_file(path, root):
        return False
    return path.suffix.lower() in CONFIG_EXTENSIONS


def test_type(path: Path, root: Path) -> str:
    parts = set(normalized_parts(path, root))
    name = path.name.lower()
    if parts & E2E_MARKERS or any(marker in name for marker in E2E_MARKERS):
        return "e2e"
    if parts & INTEGRATION_MARKERS or any(marker in name for marker in INTEGRATION_MARKERS):
        return "integration"
    return "unit"


def count_test_cases(path: Path, lines: list[str]) -> tuple[int, int]:
    ext = path.suffix.lower()
    case_count = 0
    suite_count = 0
    if ext in {".js", ".jsx", ".mjs", ".ts", ".tsx"}:
        for line in lines:
            if JS_SUITE_RE.search(line):
                suite_count += 1
            if JS_TEST_CASE_RE.search(line) and not JS_SUITE_RE.search(line):
                case_count += 1
    elif ext == ".py":
        case_count = sum(1 for line in lines if PY_TEST_CASE_RE.search(line))
    elif ext == ".go":
        case_count = sum(1 for line in lines if GO_TEST_CASE_RE.search(line))
    elif ext == ".rs":
        case_count = sum(1 for line in lines if RUST_TEST_ATTR_RE.search(line))
    return case_count, suite_count


def parse_coverage_summary(path: Path) -> dict[str, Any] | None:
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return None
    total = data.get("total")
    if not isinstance(total, dict):
        return None
    parsed: dict[str, Any] = {"source": str(path), "kind": "coverage-summary.json"}
    for key in ("lines", "statements", "functions", "branches"):
        value = total.get(key)
        if isinstance(value, dict):
            parsed[key] = {
                "pct": value.get("pct"),
                "covered": value.get("covered"),
                "total": value.get("total"),
            }
    return parsed


def parse_lcov(path: Path) -> dict[str, Any] | None:
    found = hit = branches_found = branches_hit = functions_found = functions_hit = 0
    try:
        lines = path.read_text(errors="ignore").splitlines()
    except OSError:
        return None
    for line in lines:
        if line.startswith("LF:"):
            found += int(line[3:] or 0)
        elif line.startswith("LH:"):
            hit += int(line[3:] or 0)
        elif line.startswith("BRF:"):
            branches_found += int(line[4:] or 0)
        elif line.startswith("BRH:"):
            branches_hit += int(line[4:] or 0)
        elif line.startswith("FNF:"):
            functions_found += int(line[4:] or 0)
        elif line.startswith("FNH:"):
            functions_hit += int(line[4:] or 0)
    if not found and not branches_found and not functions_found:
        return None

    def pct(part: int, whole: int) -> float | None:
        return round(part * 100 / whole, 2) if whole else None

    return {
        "source": str(path),
        "kind": "lcov.info",
        "lines": {"pct": pct(hit, found), "covered": hit, "total": found},
        "functions": {
            "pct": pct(functions_hit, functions_found),
            "covered": functions_hit,
            "total": functions_found,
        },
        "branches": {
            "pct": pct(branches_hit, branches_found),
            "covered": branches_hit,
            "total": branches_found,
        },
    }


def discover_coverage(root: Path, explicit: str | None) -> dict[str, Any] | None:
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit).expanduser())
    candidates.extend(
        [
            root / "coverage" / "coverage-summary.json",
            root / "coverage-summary.json",
            root / "coverage" / "lcov.info",
            root / "lcov.info",
        ]
    )
    for candidate in candidates:
        if not candidate.is_absolute():
            candidate = root / candidate
        if not candidate.exists():
            continue
        if candidate.name == "coverage-summary.json":
            parsed = parse_coverage_summary(candidate)
        elif candidate.name == "lcov.info":
            parsed = parse_lcov(candidate)
        else:
            parsed = parse_coverage_summary(candidate) or parse_lcov(candidate)
        if parsed:
            return parsed
    return None


def ratio(numerator: int, denominator: int) -> float:
    return round(numerator / denominator, 3) if denominator else 0.0


def analyze(root: Path, module_depth: int, coverage_path: str | None) -> dict[str, Any]:
    root = root.resolve()
    file_list = run_git_file_list(root) or walk_file_list(root)
    modules: dict[str, dict[str, Any]] = defaultdict(
        lambda: {
            "source_lines": 0,
            "test_lines": 0,
            "doc_lines": 0,
            "config_lines": 0,
            "source_files": 0,
            "test_files": 0,
            "doc_files": 0,
            "config_files": 0,
            "test_cases": {"unit": 0, "integration": 0, "e2e": 0},
            "test_suites": 0,
        }
    )
    totals = {
        "source_lines": 0,
        "test_lines": 0,
        "doc_lines": 0,
        "config_lines": 0,
        "source_files": 0,
        "test_files": 0,
        "doc_files": 0,
        "config_files": 0,
        "test_cases": {"unit": 0, "integration": 0, "e2e": 0},
        "test_suites": 0,
    }
    by_extension: Counter[str] = Counter()
    largest_source_files: list[dict[str, Any]] = []

    for path in file_list:
        if should_skip(path, root):
            continue
        lines = read_text_lines(path)
        if lines is None:
            continue
        line_count = len(lines)
        mod = module_name(path, root, module_depth)
        ext = path.suffix.lower() or "[no-ext]"
        by_extension[ext] += 1

        if is_test_file(path, root):
            kind = test_type(path, root)
            cases, suites = count_test_cases(path, lines)
            modules[mod]["test_lines"] += line_count
            modules[mod]["test_files"] += 1
            modules[mod]["test_cases"][kind] += cases
            modules[mod]["test_suites"] += suites
            totals["test_lines"] += line_count
            totals["test_files"] += 1
            totals["test_cases"][kind] += cases
            totals["test_suites"] += suites
        elif is_doc_file(path, root):
            modules[mod]["doc_lines"] += line_count
            modules[mod]["doc_files"] += 1
            totals["doc_lines"] += line_count
            totals["doc_files"] += 1
        elif is_source_file(path, root):
            rel = str(path.relative_to(root))
            modules[mod]["source_lines"] += line_count
            modules[mod]["source_files"] += 1
            totals["source_lines"] += line_count
            totals["source_files"] += 1
            largest_source_files.append({"path": rel, "lines": line_count})
        elif is_config_file(path, root):
            modules[mod]["config_lines"] += line_count
            modules[mod]["config_files"] += 1
            totals["config_lines"] += line_count
            totals["config_files"] += 1

    module_rows = []
    for name, values in modules.items():
        row = {"module": name, **values}
        row["test_to_source_ratio"] = ratio(row["test_lines"], row["source_lines"])
        row["doc_to_source_ratio"] = ratio(row["doc_lines"], row["source_lines"])
        module_rows.append(row)
    module_rows.sort(key=lambda item: item["source_lines"], reverse=True)

    source_modules = [row for row in module_rows if row["source_lines"] > 0]
    risk_indicators = {
        "modules_without_tests": [
            row["module"] for row in source_modules if row["test_lines"] == 0
        ],
        "modules_without_docs": [
            row["module"] for row in source_modules if row["doc_lines"] == 0
        ],
        "low_test_ratio_modules": [
            row["module"]
            for row in source_modules
            if row["source_lines"] >= 200 and row["test_to_source_ratio"] < 0.2
        ],
    }

    totals["test_to_source_ratio"] = ratio(totals["test_lines"], totals["source_lines"])
    totals["doc_to_source_ratio"] = ratio(totals["doc_lines"], totals["source_lines"])
    largest_source_files.sort(key=lambda item: item["lines"], reverse=True)

    return {
        "root": str(root),
        "counting_basis": "git ls-files -co --exclude-standard"
        if run_git_file_list(root) is not None
        else "filesystem traversal with standard excludes",
        "totals": totals,
        "modules": module_rows,
        "by_extension": dict(sorted(by_extension.items())),
        "largest_source_files": largest_source_files[:20],
        "coverage": discover_coverage(root, coverage_path),
        "risk_indicators": risk_indicators,
    }


def format_pct(value: Any) -> str:
    return "n/a" if value is None else f"{value}%"


def render_markdown(report: dict[str, Any]) -> str:
    totals = report["totals"]
    coverage = report.get("coverage")
    lines = [
        "# Codebase Statistics",
        "",
        f"- Root: `{report['root']}`",
        f"- Counting basis: {report['counting_basis']}",
        f"- Source: {totals['source_lines']} lines / {totals['source_files']} files",
        f"- Tests: {totals['test_lines']} lines / {totals['test_files']} files",
        f"- Docs: {totals['doc_lines']} lines / {totals['doc_files']} files",
        f"- Config: {totals['config_lines']} lines / {totals['config_files']} files",
        f"- Test/source ratio: {totals['test_to_source_ratio']}",
        f"- Doc/source ratio: {totals['doc_to_source_ratio']}",
        f"- Test cases: unit={totals['test_cases']['unit']}, integration={totals['test_cases']['integration']}, e2e={totals['test_cases']['e2e']}",
        "",
    ]
    if coverage:
        line_cov = coverage.get("lines", {})
        lines.extend(
            [
                "## Coverage",
                "",
                f"- Source: `{coverage.get('source')}`",
                f"- Lines: {format_pct(line_cov.get('pct'))} ({line_cov.get('covered')}/{line_cov.get('total')})",
                "",
            ]
        )
    else:
        lines.extend(["## Coverage", "", "- No local coverage artifact found.", ""])

    lines.extend(
        [
            "## Modules",
            "",
            "| Module | Source LOC | Test LOC | Doc LOC | Config LOC | Test/Source | Doc/Source | Unit | Integration | E2E |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in report["modules"]:
        if not (row["source_lines"] or row["test_lines"] or row["doc_lines"] or row["config_lines"]):
            continue
        cases = row["test_cases"]
        lines.append(
            f"| `{row['module']}` | {row['source_lines']} | {row['test_lines']} | {row['doc_lines']} | {row['config_lines']} | "
            f"{row['test_to_source_ratio']} | {row['doc_to_source_ratio']} | "
            f"{cases['unit']} | {cases['integration']} | {cases['e2e']} |"
        )

    lines.extend(["", "## Largest Source Files", ""])
    for item in report["largest_source_files"][:10]:
        lines.append(f"- `{item['path']}`: {item['lines']} lines")

    risk = report["risk_indicators"]
    lines.extend(
        [
            "",
            "## Risk Indicators",
            "",
            f"- Modules without tests: {', '.join(risk['modules_without_tests']) or 'none'}",
            f"- Modules without docs: {', '.join(risk['modules_without_docs']) or 'none'}",
            f"- Low test ratio modules: {', '.join(risk['low_test_ratio_modules']) or 'none'}",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate module-level codebase statistics."
    )
    parser.add_argument("--root", default=".", help="Repository root to analyze.")
    parser.add_argument(
        "--format", choices=("markdown", "json"), default="markdown", help="Output format."
    )
    parser.add_argument(
        "--module-depth",
        type=int,
        default=2,
        help="Grouping depth; apps/services/packages keep at least two path parts.",
    )
    parser.add_argument(
        "--coverage",
        default=None,
        help="Optional explicit coverage-summary.json or lcov.info path.",
    )
    args = parser.parse_args()

    report = analyze(Path(args.root), args.module_depth, args.coverage)
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
