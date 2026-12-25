"""按设备只读核对家庭、Unity 与云效代码 MCP 的用户级登记，不调用服务。"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def registrations(home):
    output = subprocess.run(
        ['codex', 'mcp', 'list', '--json'], cwd=home, capture_output=True,
        check=True, timeout=30)
    codex = {item['name'] for item in json.loads(output.stdout) if item['enabled']}
    path = home / '.gemini/config/mcp_config.json'
    raw = path.read_text() if path.exists() else ''
    servers = json.loads(raw).get('mcpServers', {}) if raw.strip() else {}
    agy = {name for name, value in servers.items() if not value.get('disabled', False)}
    return {'codex': codex, 'agy': agy}


def audit(targets, profile, registered):
    result = {}
    for name, profiles in targets.items():
        hosts = [host for host, entries in registered.items() if name in entries]
        if profile in profiles:
            state = 'present' if set(hosts) == {'codex', 'agy'} else 'missing'
        else:
            state = 'unexpected' if hosts else 'absent'
        result[name] = {'state': state, 'hosts': hosts}
    return result


def main():
    targets = json.loads((ROOT / 'config/capabilities.json').read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', required=True, choices=('mac', 'home', 'personal', 'work'))
    args = parser.parse_args()
    try:
        result = audit(targets, args.profile, registrations(Path.home()))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError) as exc:
        print('无法读取 MCP 清单，请检查命令或配置文件格式', type(exc).__name__, file=sys.stderr)
        return 2
    print(json.dumps({'profile': args.profile, 'mcp': result}, ensure_ascii=False, indent=2))
    return int(any(row['state'] in ('missing', 'unexpected') for row in result.values()))


if __name__ == '__main__':
    raise SystemExit(main())
