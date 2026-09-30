---
name: kds-release-notes
description: Use when preparing, reviewing, editing, or publishing KDS release notes; generate English primary GitHub Release notes with Chinese and Turkish GitHub-rendered repo page links, classify branch changes into features, fixes, ops, docs/tests, and breaking or system-impact changes, and verify release evidence before publishing.
---

# KDS Release Notes

Use this skill for KDS release-note work in `/Users/yangai/FutureSpace/workspaces/kds`.

## Required Context

Read these first:

1. `AGENTS.md`
2. `docs/release-notes-policy.md`
3. Relevant package README for the release target:
   - gateway appliance: `apps/gateway-appliance/README.md`
   - execution: `apps/execution/README.md`

## Evidence Collection

Before drafting notes, establish:

- current branch and upstream: `git status -sb`
- default/base branch: usually `origin/main`
- commit range: `git log --oneline <base>..HEAD`
- file scope: `git diff --stat <base>...HEAD` and `git diff --name-status <base>...HEAD`
- release target: app, channel, tag/version, and artifact names
- verification that actually ran: local commands, workflow run URL/status, release asset list

Do not treat AI summary as evidence. Label inferred summaries as AI-assisted if needed.

## Output Contract

Default GitHub Release body is English.

Chinese and Turkish versions live as repository Markdown pages:

- `docs/releases/<release-tag>/zh-CN.md`
- `docs/releases/<release-tag>/tr-TR.md`

When those pages exist, the first non-title line must link to the GitHub-rendered pages:

```md
[中文版本](https://github.com/<owner>/<repo>/blob/<docs-commit>/docs/releases/<release-tag>/zh-CN.md) · [Türkçe sürüm](https://github.com/<owner>/<repo>/blob/<docs-commit>/docs/releases/<release-tag>/tr-TR.md)
```

Generate one English `release-notes.md` body. Do not upload Chinese/Turkish Markdown as Release assets because GitHub serves those asset links as downloads. Do not use same-page Release anchors as the primary localized navigation because Safari may not reliably jump on GitHub Release pages.

## Required Structure

Use this structure for the English body:

```md
# <Release Name>

[中文版本](https://github.com/<owner>/<repo>/blob/<docs-commit>/docs/releases/<release-tag>/zh-CN.md) · [Türkçe sürüm](https://github.com/<owner>/<repo>/blob/<docs-commit>/docs/releases/<release-tag>/tr-TR.md)

## English Summary

## Changes

### Features

### Bug Fixes

### Ops / CI / Packaging

### Docs / Tests / Internal

## Breaking or System Impact

### Breaking Changes

### System Impact

## Verification

## Known Risks

## Build Info

## Assets
```

The Chinese and Turkish pages should preserve the same sections and risk level. Translation can be natural, but must not drop risk, verification, or required action items.

## Classification Rules

- `Features`: user-visible or operator-visible new capability.
- `Bug Fixes`: broken behavior, failing tests, runtime failures, packaging failures, or misleading docs fixed.
- `Ops / CI / Packaging`: GitHub Actions, release permissions, installer packaging, artifact naming, build metadata, environment injection, deployment scripts.
- `Docs / Tests / Internal`: docs, tests, type/lint cleanup, refactors, internal maintenance.

## Breaking Or System Impact

Use `Breaking Changes` for changes that require consumers/operators/integrations to change behavior:

- API request/response contract changes.
- newly required environment variables or changed env meaning.
- DB schema, retention, cleanup, migration, rollback assumption changes.
- install/update/release flow changes.
- old workflow/config/device identity formats no longer working.

Use `System Impact` for behavior that can affect store operation or support even if compatible:

- order routing, production projection, broadcast, screen visibility, command semantics.
- polling, MQTT, retry, outbox, backlog, cloud bridge.
- retention/archive/startup/maintenance task behavior.
- gateway leader/follower, binding/unbinding, catch-up, reset.
- performance, capacity, startup timing, CI/release gates.

For each non-empty impact item, write:

```md
- Change:
  Impact:
  Who is affected:
  Required action:
  Rollback / mitigation:
```

If none are found, write `None identified.` Do not delete the section.

## Release Tag Strategy

KDS GitHub Release tags are immutable release identities. Keep them app-scoped and versioned:

```txt
<app>-<channel>-v<version>
```

Examples:

- `gateway-appliance-uat-v0.1.0-20260423.40.1`
- `execution-uat-v0.1.0-20260423.40.1`

Do not use one fixed tag such as `gateway-appliance-uat` as the Release tag. A moving alias tag or manifest can be added later if needed, but it should not replace immutable Release tags.

## Verification Rules

Only claim checks that actually ran. Include command names and outcomes. For GitHub workflows, include run URL/status. For releases, include asset names and tag.

If verification is partial or missing, put the gap under `Known Risks`.

## Publishing Notes

For current KDS Windows release workflows, deterministic fallback notes are generated by:

```bash
node scripts/release-windows-package.mjs write-notes \
  --context <release-context.json> \
  --meta <build-meta.json> \
  --output <release-notes.md> \
  --zh-url <github-rendered-zh-page-url> \
  --tr-url <github-rendered-tr-page-url>
```

When Codex prepares a richer AI-assisted release note before or after publication, keep the same file layout and structure. If localized page URLs are not available yet, omit `--zh-url` and `--tr-url` and add them in a later Release edit.

If the workflow creates the Release before the localized pages exist, commit the localized pages first, then edit the Release body with commit-pinned links to those pages.
