"""从同一份源生成 Antigravity 插件，默认只核对安装状态。"""
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build(dest):
    plugin = dest / 'astack'
    source = ROOT / 'plugins/astack'
    plugin.mkdir()
    for name in ('plugin.json', 'LICENSE', 'source-lock.json'):
        shutil.copyfile(source / name, plugin / name)
    for name in ('upstream', 'skills'):
        shutil.copytree(source / name, plugin / name)
    harness = Path('docs/harness/agy.md')
    (plugin / harness.parent).mkdir(parents=True)
    shutil.copyfile(source / harness, plugin / harness)
    for path in plugin.glob('skills/*/SKILL.md'):
        text = path.read_text().replace('docs/harness/codex.md', str(harness))
        path.write_text(text.replace('Codex', 'Antigravity'))

    extra = dest / 'personal-skills'
    extra.mkdir()
    (extra / 'plugin.json').write_text(json.dumps({
        'name': extra.name, 'version': '1.0.0', 'description': '个人研发辅助技能',
    }))
    for name in ('business-code-comments', 'closeout-and-archive-task', 'codebase-statistics'):
        folder = extra / 'skills' / name
        shutil.copytree(ROOT / 'skills' / name, folder, ignore=shutil.ignore_patterns('agents', '__pycache__'))
        path = folder / 'SKILL.md'
        text = path.read_text().replace('Codex', 'Antigravity')
        text = text.replace('~/.codex/skills/', '~/.gemini/config/plugins/personal-skills/skills/')
        if name == 'business-code-comments':
            text = text.split('\n---\n')[0] + '\n---\n\n使用 astack 的 `no-comments` 技能。已经检查过的内容只补查增量。\n'
        if name == 'closeout-and-archive-task':
            text = '\n'.join('5. 仅通过宿主提供的归档操作执行。缺少该能力时明确告知未归档。'
                             if line.startswith('5. 调用原生') else line for line in text.splitlines()) + '\n'
        path.write_text(text)


def check(plugin, installed):
    row = next((item for item in installed if item['name'] == plugin.name), None)
    if not row:
        return 'missing'
    if not row['enabled']:
        return 'disabled'
    root = Path(row['path'])
    if set(row.get('skills', [])) != {p.name for p in (plugin / 'skills').iterdir()}:
        return 'mismatch'
    for path in plugin.rglob('*'):
        if path.is_file():
            target = root / path.relative_to(plugin)
            if not target.is_file() or path.read_bytes() != target.read_bytes():
                return 'mismatch'
    return 'ok'


def status(plugins):
    rows = json.loads(subprocess.check_output(['agy', 'plugin', 'list', '--json']))
    return {p.name: check(p, rows) for p in plugins}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('verify', 'install'), default='verify', nargs='?')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        build(Path(tmp))
        plugins = sorted(Path(tmp).iterdir())
        states = status(plugins)
        if args.action == 'install' and set(states.values()) <= {'ok', 'missing'}:
            pending = [p for p in plugins if states[p.name] == 'missing']
            for p in pending:
                target = Path.home() / '.gemini/config/plugins' / p.name
                if target.exists() or target.is_symlink():
                    raise SystemExit('保留未登记的已有目录 ' + str(target))
            for p in pending:
                subprocess.run(['agy', 'plugin', 'install', str(p)], check=True)
            states = status(plugins)
        print(json.dumps(states))
        return int(any(value != 'ok' for value in states.values()))


if __name__ == '__main__':
    raise SystemExit(main())
