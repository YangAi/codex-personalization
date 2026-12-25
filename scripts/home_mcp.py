"""家庭服务的本地 stdio 入口，仅复用现有的家庭服务授权。"""
import argparse
import json
import os
import shlex
import subprocess
import sys
import tomllib
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('service', choices=['home-assistant', 'home-assistant-direct', 'moviepilot', 'mijiaflow'])
    service = parser.parse_args().service
    home = Path.home()
    os.chdir(home)
    if service == 'home-assistant':
        auth = json.loads((home / '.config/hometwin/ha.json').read_text())
        client = Path(sys.executable).with_name('ha-mcp')
        os.environ.update(HOMEASSISTANT_URL=auth['url'], HOMEASSISTANT_TOKEN=auth['token'],
                          NO_PROXY='*', no_proxy='*')
        os.execv(client, [str(client)])

    direct = service == 'home-assistant-direct'
    if direct:
        service = 'home-assistant'
    config = tomllib.loads((home / '.codex/config.toml').read_text())['mcp_servers'][service]
    if not config.get('enabled', True):
        raise SystemExit('本机已停用 ' + service)
    if service == 'mijiaflow':
        os.execv(config['command'], [config['command'], *config['args']])

    if direct and set(config) - {'enabled', 'url'}:
        raise SystemExit('请核对 Home Assistant 的直连接入方式和权限')
    if not direct and config['url'] != 'http://127.0.0.1:3001/api/v1/mcp':
        raise SystemExit('请先核对 Station 的 MoviePilot 本机地址')
    from fastmcp.client.transports import StreamableHttpTransport
    from fastmcp.server import create_proxy

    os.environ.update(NO_PROXY='*', no_proxy='*')
    headers = {}
    if not direct:
        helper = shlex.split(config['http_headers_helper'])
        headers = json.loads(subprocess.check_output(helper, timeout=10, stderr=subprocess.DEVNULL))
    transport = StreamableHttpTransport(config['url'], headers=headers)
    create_proxy(transport, name='Home Assistant' if direct else 'MoviePilot').run(
        transport='stdio', show_banner=False)


if __name__ == '__main__':
    main()
