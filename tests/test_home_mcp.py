import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/home_mcp.py'


class HomeMCPTest(unittest.TestCase):
    def test_disabled_and_nonlocal_targets_do_not_start_helper(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / '.codex/config.toml'
            path.parent.mkdir()
            for enabled, message in [('false', '已停用'), ('true', '本机地址')]:
                path.write_text('[mcp_servers.moviepilot]\nenabled = ' + enabled +
                                '\nurl = "https://example.org/api/v1/mcp"\n')
                p = subprocess.run([sys.executable, '-I', str(SCRIPT), 'moviepilot'],
                                   env={'HOME': tmp}, capture_output=True, text=True)
                self.assertNotEqual(p.returncode, 0)
                self.assertIn(message, p.stderr)

    def test_direct_does_not_drop_host_restrictions(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / '.codex/config.toml'
            path.parent.mkdir()
            for setting, message in [('enabled = false', '已停用'), ('enabled_tools = ["read"]', '权限')]:
                path.write_text('[mcp_servers.home-assistant]\nurl = "http://example.org/private"\n' + setting)
                result = subprocess.run([sys.executable, '-I', str(SCRIPT), 'home-assistant-direct'],
                                        env={'HOME': tmp}, capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertNotIn('private', result.stderr)
