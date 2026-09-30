---
name: codebase-statistics
description: Measure repository size, module-level code lines, documentation lines, test code lines, source/test/doc ratios, unit/integration/e2e test file and test case counts, coverage summaries, and maintainability indicators. Use when Codex is asked to count LOC, summarize codebase scale, compare modules, assess test investment, prepare release/readiness/review metrics, or produce codebase statistics reports.
---

# Codebase Statistics

## Overview

Use this skill to produce repeatable codebase metrics instead of ad hoc line counts. The default workflow reports module-level source code, documentation, tests, ratios, test case counts by type, coverage when available, and high-signal risk indicators.

## Quick Start

Run the bundled script from the repository root:

```bash
python3 ~/.codex/skills/codebase-statistics/scripts/codebase_stats.py --root .
```

Useful variants:

```bash
python3 ~/.codex/skills/codebase-statistics/scripts/codebase_stats.py --root . --format json
python3 ~/.codex/skills/codebase-statistics/scripts/codebase_stats.py --root . --coverage coverage/coverage-summary.json
python3 ~/.codex/skills/codebase-statistics/scripts/codebase_stats.py --root . --module-depth 2
```

## Reporting Workflow

1. Identify the repository root. Prefer the current working directory unless the user names a path.
2. Run the script and inspect the output before summarizing.
3. If coverage is absent, say coverage is not available from local artifacts; do not infer it from test counts.
4. Present the result by decision value:
   - total source lines, test lines, documentation lines
   - configuration lines when they are material
   - source/test and source/doc ratios
   - module table sorted by source lines
   - unit/integration/e2e test case counts
   - coverage, if found
   - largest files and modules with weak test/doc ratios
5. State the counting basis: generated from Git-visible files when inside a Git repo; otherwise from filesystem traversal with standard excludes.

## Counting Rules

- Source code excludes test files, documentation files, configuration files, generated artifacts, dependencies, logs, lockfiles, binary files, and coverage output.
- Configuration includes JSON/YAML/TOML/XML files that are not test fixtures or docs. Report it separately because CI, package, and deployment configuration is important but should not inflate application source LOC.
- Test code includes files matched by test-oriented names or directories such as `*.test.*`, `*.spec.*`, `__tests__`, `test`, `tests`, `e2e`, `playwright`, and `cypress`.
- Documentation includes `.md`, `.mdx`, `.rst`, `.adoc`, and common docs paths.
- Test type is inferred from file path:
  - `e2e`: paths or names containing `e2e`, `playwright`, `cypress`, or `acceptance`
  - `integration`: paths or names containing `integration`, `integrations`, `int`, `contract`, or `api`
  - `unit`: all other test files
- Test case counts are heuristic. For JS/TS they count top-level-looking `it(...)`, `test(...)`, and framework variants. For Python/Go/Rust they count common test function declarations. Treat them as useful inventory metrics, not a substitute for running the test suite.
- Coverage is parsed only from existing artifacts. Prefer `coverage/coverage-summary.json`; fall back to `lcov.info`.

## High-Value Indicators

Always call out these when they materially affect judgment:

- `test_to_source_ratio`: low values can indicate thin test investment, especially for runtime/business modules.
- `doc_to_source_ratio`: low values can indicate weak operational or onboarding documentation.
- `largest_source_files`: large files are review and maintenance hotspots.
- `modules_without_tests`: source-bearing modules with zero test lines.
- `modules_without_docs`: source-bearing modules with zero documentation lines.
- `coverage_lines_pct`: only when a coverage artifact exists.
- `config_lines`: large configuration surfaces can indicate CI/release/package complexity.

## Output Guidance

Keep the user-facing summary concise. For engineering review, use this shape:

```text
结论
总体规模
模块分布
测试分布
覆盖率
高风险指标
口径说明
```

When the user asks for an artifact, save JSON with `--format json > codebase-statistics.json` or markdown with `--format markdown > codebase-statistics.md`.

## Script

The deterministic implementation lives at:

```text
~/.codex/skills/codebase-statistics/scripts/codebase_stats.py
```

Read or patch the script only when the current repository needs a counting rule the default implementation does not cover.
