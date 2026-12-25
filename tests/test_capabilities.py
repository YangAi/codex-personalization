import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import capabilities


class CapabilityTests(unittest.TestCase):
    def test_device_boundaries(self):
        targets = json.loads((ROOT / 'config/capabilities.json').read_text())
        expected = {'mac': 5, 'home': 4, 'personal': 1, 'work': 1}
        for profile, count in expected.items():
            report = capabilities.audit(targets, profile, {'codex': set(targets), 'agy': set(targets)})
            self.assertEqual(sum(row['state'] == 'present' for row in report.values()), count)
            self.assertEqual(report['yunxiao']['state'], 'present' if profile in ('mac', 'work') else 'unexpected')
            self.assertEqual(report['unity']['state'], 'unexpected' if profile == 'work' else 'present')
            self.assertEqual(report['moviepilot']['state'], 'present' if profile in ('mac', 'home') else 'unexpected')

    def test_partial_registration_is_missing(self):
        for host in ('codex', 'agy'):
            registered = {'codex': set(), 'agy': set()}
            registered[host].add('unity')
            report = capabilities.audit({'unity': ['personal']}, 'personal', registered)
            self.assertEqual(report['unity'], {'state': 'missing', 'hosts': [host]})
            report = capabilities.audit({'unity': ['personal']}, 'work', registered)
            self.assertEqual(report['unity']['state'], 'unexpected')

    @patch('capabilities.subprocess.run')
    def test_empty_config_disabled_and_host_visibility(self, run):
        run.return_value.stdout = b'[{"name":"unity","enabled":false}]'
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            path = home / '.gemini/config/mcp_config.json'
            path.parent.mkdir(parents=True)
            path.touch()
            targets = {'unity': ['personal']}
            report = capabilities.audit(targets, 'personal', capabilities.registrations(home))
            self.assertEqual(report['unity']['state'], 'missing')
            path.write_text('{"mcpServers":{"unity":{},"moviepilot":{"disabled":true}}}')
            self.assertEqual(capabilities.registrations(home), {'codex': set(), 'agy': {'unity'}})
            path.write_text('{')
            with self.assertRaises(json.JSONDecodeError):
                capabilities.registrations(home)
