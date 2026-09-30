#!/usr/bin/env python3
"""将受管理的静态规则链接到指定 home，并在替换前保存原项。"""

import argparse
import datetime
import hashlib
import json
import os
import stat
import sys
import uuid
from pathlib import Path


AGENT_NAMES = (
    "bounded-worker.toml", "correctness-reviewer.toml", "protocol-worker.toml",
    "scope-reviewer.toml",
)
SKILL_NAMES = (
    "artifact-template-shangri-la-template", "artifact-template-tictoc-it",
    "business-code-comments", "closeout-and-archive-task", "codebase-statistics",
    "complexity-review", "kds-release-notes", "playwright",
    "temporary-html-workbench", "tools-start-add-service", "archify", "impeccable",
    "shadcn",
)
AGENT_SKILLS = set(("archify", "impeccable", "shadcn"))
def repo_root():
    return Path(__file__).resolve().parents[1]
def exists(path):
    return os.path.lexists(str(path))
def ignored(name):
    return name in (".DS_Store", "__pycache__") or name.endswith(".pyc")
def digest(path):
    content = hashlib.sha256()
    with open(str(path), "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            content.update(chunk)
    return content.hexdigest()
def snapshot(path):
    """返回内容与文件执行位快照；运行碎片不参与普通目录的等价判断。"""
    if not exists(path):
        return ("missing",)
    mode = os.lstat(str(path)).st_mode
    if stat.S_ISLNK(mode):
        return ("link", os.readlink(str(path)))
    if stat.S_ISREG(mode):
        return ("file", digest(path), bool(mode & 0o111))
    if stat.S_ISDIR(mode):
        children = []
        for child in sorted(path.iterdir(), key=lambda item: item.name):
            if not ignored(child.name):
                children.append((child.name, snapshot(child)))
        return ("directory", tuple(children))
    return ("other",)
def within(path, parent):
    try:
        return os.path.commonpath((os.path.realpath(str(path)), os.path.realpath(str(parent)))) == os.path.realpath(str(parent))
    except ValueError:
        return False
def validate_source(path):
    """拒绝缺失源及越出受管理目录的符号链接，避免链接到未审计内容。"""
    if not exists(path) or path.is_symlink():
        raise ValueError("无效管理源: %s" % path)
    if not path.is_file() and not path.is_dir():
        raise ValueError("管理源不是文件或目录: %s" % path)
    for child in path.rglob("*") if path.is_dir() else ():
        if child.is_symlink() and not within(child, path):
            raise ValueError("管理源含逃逸符号链接: %s" % child)
def mappings(home, repo):
    items = [(repo / "global" / "AGENTS.md", home / ".codex" / "AGENTS.md", "agents")]
    for name in AGENT_NAMES:
        items.append((repo / "agents" / name, home / ".codex" / "agents" / name, "agent"))
    for name in SKILL_NAMES:
        base = ".agents" if name in AGENT_SKILLS else ".codex"
        items.append((repo / "skills" / name, home / base / "skills" / name, "skill"))
    return items
def expected_link(target, source):
    return target.is_symlink() and os.path.realpath(str(target)) == os.path.realpath(str(source))
def plan(home, repo, replace_agents_hash=None):
    items = mappings(home, repo)
    conflicts, planned = [], []
    override = home / ".codex" / "AGENTS.override.md"
    if exists(override) and os.path.getsize(str(override)):
        conflicts.append(str(override))
    for source, target, kind in items:
        try:
            validate_source(source)
        except ValueError as error:
            conflicts.append(str(error))
            continue
        before = snapshot(target)
        if before == ("missing",):
            action = "create"
        elif expected_link(target, source):
            action = "managed"
        elif target.is_symlink():
            conflicts.append(str(target))
            continue
        elif before == snapshot(source):
            action = "replace"
        elif kind == "agents" and before[0] == "file" and replace_agents_hash == digest(target):
            action = "replace"
        else:
            conflicts.append(str(target))
            continue
        planned.append({"source": source, "target": target, "action": action, "before": before})
    return planned, conflicts
def result(mode, planned, conflicts, backup=None):
    actions = [item["action"] for item in planned]
    summary = {"created": actions.count("create"), "replaced": actions.count("replace"),
               "managed": actions.count("managed")}
    return {"mode": mode, "summary": summary, "backup": str(backup) if backup else None,
            "conflicts": conflicts}
def backup_dir(home):
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    root = home / ".codex" / "personalization-backups" / (stamp + "-" + uuid.uuid4().hex[:8])
    (root / "originals").mkdir(parents=True, mode=0o700)
    os.chmod(str(root), 0o700)
    os.chmod(str(root / "originals"), 0o700)
    return root
def write_mapping(root, planned):
    # 映射只保留恢复所需的路径和动作，不把本机配置内容写入元数据。
    records = [{"path": str(item["target"]), "action": item["action"]} for item in planned if item["action"] != "managed"]
    with open(str(root / "mapping.json"), "w") as handle:
        json.dump(records, handle, separators=(",", ":"))
def apply(plan_items, home):
    pending = [item for item in plan_items if item["action"] != "managed"]
    if not pending:
        return None
    root = backup_dir(home)
    write_mapping(root, pending)
    moved, linked = [], []
    try:
        for index, item in enumerate(pending):
            target, source = item["target"], item["source"]
            target.parent.mkdir(parents=True, exist_ok=True)
            if item["action"] == "replace":
                saved = root / "originals" / ("%03d" % index)
                os.rename(str(target), str(saved))
                moved.append((item, saved))
            os.symlink(str(source), str(target))
            linked.append(item)
    except Exception:
        # 仅删除本轮刚建且仍指向预期源的链接，随后将已移动原项逐个归位。
        for item in reversed(linked):
            if expected_link(item["target"], item["source"]):
                os.unlink(str(item["target"]))
        for item, saved in reversed(moved):
            if exists(saved) and not exists(item["target"]):
                os.rename(str(saved), str(item["target"]))
        raise
    return root
def run(home, apply_changes=False, replace_agents_hash=None, repo=None):
    """执行纯预检或受控链接；冲突和竞态均在写入前返回，不覆盖本地差异。"""
    home, repo = Path(home), Path(repo) if repo else repo_root()
    planned, conflicts = plan(home, repo, replace_agents_hash)
    if conflicts:
        return result("apply" if apply_changes else "dry-run", planned, conflicts)
    if not apply_changes:
        return result("dry-run", planned, [])
    # 执行前复验每个目标，避免预检之后悄然覆盖并发写入。
    fresh, conflicts = plan(home, repo, replace_agents_hash)
    if conflicts or any(item["before"] != other["before"] for item, other in zip(planned, fresh)):
        return result("apply", planned, conflicts or ["目标在预检后发生变化"])
    root = apply(fresh, home)
    return result("apply", fresh, [], root)
def main(argv=None):
    parser = argparse.ArgumentParser(description="链接 Codex 静态个性化文件")
    parser.add_argument("--apply", action="store_true", dest="apply_changes")
    parser.add_argument("--home", default=str(Path.home()))
    parser.add_argument("--replace-agents-sha256")
    args = parser.parse_args(argv)
    output = run(args.home, args.apply_changes, args.replace_agents_sha256)
    print(json.dumps(output, separators=(",", ":")))
    return 2 if output["conflicts"] else 0


if __name__ == "__main__":
    sys.exit(main())
