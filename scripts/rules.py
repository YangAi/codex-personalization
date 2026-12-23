"""组合全局协作规则。默认预检，只有已知旧版本或未改动的生成文件允许迁移。"""
import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ('mac', 'home', 'personal', 'work')
TARGETS = {
    'codex': '.codex/AGENTS.md',
    'agy': '.gemini/GEMINI.md',
    'orca': '.local/share/personalization/orca.md',
}
BASE = '7463334035223b9d7948b8f3d0d496f21778be02923627698ba4fd296731dacd'
LEGACY = {
    ('mac', 'codex'): '93ce592244bcafc08742f39294723388698914d39104e7ea8a66f91f2deacf00',
    ('home', 'codex'): 'fcf0496219e4fc0c6b61778c0a13bfb5bcb301126003067c0d7c5bce6380d08e',
    ('home', 'agy'): '119f083e81aeb8bd25af20c9eb18d2a71e995a57858f38ad18c05796d4cbf559',
    ('personal', 'codex'): BASE,
    ('work', 'codex'): BASE,
}
ROUTING = {
    'mac': ('codex-delegation.md', 'df2b5d0bd6b6c9029e8ad87beb58f5c799d0dfa979fcc6afda81c30af9bd799b'),
    'home': ('gemini-plan-codex-build.md', '7c74fa7c9c99390c9520c41c53fb998a943b4de0a0526372e4e02332dfc255d9'),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def header(profile, tool, body):
    return ('<!-- personalization %s %s %s -->' % (profile, tool, digest(body))).encode()


def render(profile, tool):
    if tool == 'orca':
        files = ['rules/orca.md']
    else:
        files = ['rules/common.md', 'adapters/%s.md' % tool, 'profiles/%s.md' % profile]
    body = b'\n\n'.join((ROOT / f).read_bytes().strip() for f in files) + b'\n'
    return header(profile, tool, body) + b'\n' + body


def targets(profile):
    paths = dict(TARGETS)
    if profile in ROUTING:
        paths['routing'] = '.gemini/config/rules/' + ROUTING[profile][0]
    return paths


def fingerprint(path):
    if path.is_symlink():
        return 'link:' + os.readlink(str(path))
    if not path.exists():
        return None
    return digest(path.read_bytes()) if path.is_file() else 'not-file'


def known(home, path, profile, tool, before):
    if before is None:
        return True
    if tool == 'routing':
        return before == ROUTING[profile][1]
    if path.is_symlink():
        sources = [root / 'global/AGENTS.md' for root in
                   (ROOT, home / '.local/share/codex-personalization')]
        return (tool == 'codex' and profile in ('personal', 'work')
                and path.resolve() in sources and path.is_file() and digest(path.read_bytes()) == BASE)
    if before == LEGACY.get((profile, tool)):
        return True
    if not path.is_file():
        return False
    first, _, body = path.read_bytes().partition(b'\n')
    return first == header(profile, tool, body)


def backup_root(home):
    return home / '.local/share/personalization-backups'


def restore(home, backup):
    if backup.resolve().parent != backup_root(home).resolve() or backup.is_symlink():
        raise ValueError('备份目录不属于当前用户的规则安装记录')
    record = json.loads((backup / 'changes.json').read_text())
    paths = targets(record['profile'])
    changes = record['changes']
    for tool, (before, after) in changes.items():
        if fingerprint(home / paths[tool]) != after or fingerprint(backup / tool) != before:
            raise ValueError('安装后目标或备份已变更，保留现场 ' + tool)
    for tool, (before, after) in changes.items():
        path = home / paths[tool]
        if before is None:
            path.unlink()
        else:
            os.replace(str(backup / tool), str(path))


def install(home, profile, changes, outputs):
    root = backup_root(home)
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix=profile + '-', dir=str(root)))
    paths = targets(profile)
    record = {'profile': profile, 'changes': changes}
    (backup / 'changes.json').write_text(json.dumps(record, indent=2))
    moved, written = [], []
    try:
        for tool, (before, after) in changes.items():
            path = home / paths[tool]
            path.parent.mkdir(parents=True, exist_ok=True)
            if fingerprint(path) != before or not known(home, path, profile, tool, before):
                raise ValueError('预检后发生变更 ' + str(path))
            if before is not None:
                os.rename(str(path), str(backup / tool))
                moved.append(tool)
            if after is not None:
                with tempfile.NamedTemporaryFile(dir=str(path.parent)) as f:
                    f.write(outputs[tool])
                    f.flush()
                    os.link(f.name, path)
                    written.append(tool)
        for tool, (_, after) in changes.items():
            if fingerprint(home / paths[tool]) != after:
                raise ValueError('写后核对失败 ' + tool)
    except Exception:
        for tool in reversed(written):
            path = home / paths[tool]
            if fingerprint(path) == changes[tool][1]:
                path.unlink()
        for tool in reversed(moved):
            path = home / paths[tool]
            if not os.path.lexists(str(path)):
                os.rename(str(backup / tool), str(path))
        raise
    return str(backup)


def run(home, profile, action):
    outputs = {tool: render(profile, tool) for tool in TARGETS}
    conflicts, changes = [], {}
    override = home / '.codex/AGENTS.override.md'
    if os.path.lexists(str(override)) and (not override.is_file() or override.stat().st_size):
        conflicts.append(str(override))
    for tool, rel in targets(profile).items():
        path = home / rel
        before = fingerprint(path)
        after = digest(outputs[tool]) if tool in outputs else None
        if before == after:
            continue
        if not known(home, path, profile, tool, before):
            conflicts.append(str(path))
        else:
            changes[tool] = [before, after]
    backup = None
    if action == 'apply' and not conflicts and changes:
        backup = install(home, profile, changes, outputs)
    return dict(profile=profile, action=action, pending=list(changes) if not backup else [],
                conflicts=conflicts, backup=backup)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', nargs='?', default='plan', choices=('plan', 'apply', 'verify', 'restore'))
    parser.add_argument('--profile', choices=PROFILES)
    parser.add_argument('--backup', type=Path)
    args = parser.parse_args()
    if args.action == 'restore':
        if not args.backup:
            parser.error('restore 需要 --backup')
        restore(Path.home(), args.backup)
        return 0
    if not args.profile:
        parser.error('请指定 --profile')
    result = run(Path.home(), args.profile, args.action)
    print(json.dumps(result, ensure_ascii=False))
    return 2 if result['conflicts'] or (args.action == 'verify' and result['pending']) else 0


if __name__ == '__main__':
    raise SystemExit(main())
