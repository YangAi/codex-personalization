import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import agy_plugins


class AgyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        agy_plugins.build(self.root)

    def test_entry_points_and_host_boundaries(self):
        entries = list(self.root.glob('astack/skills/*/SKILL.md'))
        self.assertEqual(len(entries), 59)
        for entry in entries:
            text = entry.read_text()
            self.assertIn('../../docs/harness/agy.md', text)
            self.assertNotIn('Codex', text)
            for link in re.findall(r'\]\(([^)]+)\)', text):
                self.assertTrue((entry.parent / link).is_file(), link)
        poteto = self.root / 'astack/skills/poteto-mode/SKILL.md'
        self.assertIn('disable-model-invocation: true', poteto.read_text())
        extra = self.root / 'personal-skills/skills'
        self.assertEqual({p.name for p in extra.iterdir()},
                         {'business-code-comments', 'closeout-and-archive-task', 'codebase-statistics'})
        for entry in extra.glob('*/SKILL.md'):
            self.assertNotIn('.codex/', entry.read_text())
            self.assertNotIn('set_thread_archived', entry.read_text())
        self.assertTrue((extra / 'codebase-statistics/scripts/codebase_stats.py').is_file())

    def test_missing_disabled_and_stale(self):
        plugin = self.root / 'astack'
        row = dict(name='astack', path=str(plugin), enabled=True,
                   version=json.loads((plugin / 'plugin.json').read_text())['version'],
                   skills=[p.name for p in (plugin / 'skills').iterdir()])
        self.assertEqual(agy_plugins.check(plugin, []), 'missing')
        self.assertEqual(agy_plugins.check(plugin, [row]), 'ok')
        self.assertEqual(agy_plugins.check(plugin, [dict(row, enabled=False)]), 'disabled')
        self.assertEqual(agy_plugins.check(plugin, [dict(row, skills=[])]), 'mismatch')
        with tempfile.TemporaryDirectory() as other:
            self.assertEqual(agy_plugins.check(plugin, [dict(row, path=other)]), 'mismatch')
