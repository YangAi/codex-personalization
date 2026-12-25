import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import rules


class RulesTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.codex = self.home / '.codex/AGENTS.md'
        self.agy = self.home / '.gemini/GEMINI.md'

    def run_rules(self, action='apply', profile='work'):
        return rules.run(self.home, profile, action)

    def test_profiles_and_hosts(self):
        common = (ROOT / 'rules/common.md').read_bytes().strip()
        for profile in rules.PROFILES:
            for tool in ('codex', 'agy'):
                text = rules.render(profile, tool)
                self.assertEqual(text.count(common), 1)
                for other in rules.PROFILES:
                    section = (ROOT / 'profiles' / (other + '.md')).read_bytes().strip()
                    self.assertEqual(text.count(section), int(other == profile))
                for name in (b'orca-cli', b'orchestration', b'orca-computer-use'):
                    self.assertNotIn(name, text)
                self.assertEqual(b'fork_turns' in text, tool == 'codex')
                for skill in (b'poteto-mode', b'no-comments', b'principle-prove-it-works'):
                    self.assertIn(skill, text)
                self.assertEqual(b'Antigravity' in text, tool == 'agy')
                self.assertEqual(b'op-agent' in text, profile == 'mac')
                self.assertEqual(b'station-player.' in text, profile == 'home')
                self.assertIn(b'startctl dispose', text)

    def test_orca_index_only_for_structured_chat(self):
        backup = Path(self.run_rules()['backup'])
        index = self.home / rules.TARGETS['orca']
        command = next(line for line in self.codex.read_text().splitlines()
                       if line.startswith('if [ "${ORCA_STRUCTURED_SESSION:-}"'))
        for marker, session in [('', ''), ('1', ''), ('', 'abc'), ('0', 'abc'), ('1', 'abc')]:
            env = dict(HOME=str(self.home), ORCA_STRUCTURED_SESSION=marker,
                       ORCA_AGENT_SESSION_ID=session, ORCA_TERMINAL_HANDLE='terminal')
            result = subprocess.check_output(['sh', '-c', command], env=env)
            self.assertEqual(result, index.read_bytes() if marker == '1' and session else b'')
        for name in ('orca-cli', 'orchestration', 'orca-computer-use'):
            self.assertIn(name, index.read_text())
        rules.restore(self.home, backup)
        self.assertFalse(index.exists())

    def test_plan_apply_verify_and_repeat(self):
        self.assertEqual(self.run_rules('plan')['pending'], list(rules.TARGETS))
        self.assertFalse(list(self.home.iterdir()))
        self.run_rules()
        self.assertFalse(self.run_rules('verify')['pending'])
        self.assertIsNone(self.run_rules()['backup'])
        self.assertTrue(self.run_rules(profile='personal')['conflicts'])

    def test_keep_changes_and_override(self):
        self.run_rules()
        self.agy.write_text('local edits')
        self.codex.unlink()
        self.assertTrue(self.run_rules()['conflicts'])
        self.assertFalse(self.codex.exists())
        self.agy.unlink()
        self.codex.with_name('AGENTS.override.md').write_text('override')
        self.assertTrue(self.run_rules()['conflicts'])
        self.assertFalse(self.agy.exists())

    def test_legacy_and_rollback(self):
        self.codex.parent.mkdir()
        self.codex.symlink_to(ROOT / 'global/AGENTS.md')
        b = self.run_rules()['backup']
        self.assertFalse(self.codex.is_symlink())
        self.agy.write_text('edited')
        with self.assertRaises(ValueError):
            rules.restore(self.home, Path(b))
        self.assertFalse(self.codex.is_symlink())
        self.agy.write_bytes(rules.render('work', 'agy'))
        rules.restore(self.home, Path(b))
        self.assertTrue(self.codex.is_symlink())
        self.assertFalse(self.agy.exists())

    def test_no_unknown_links(self):
        self.codex.parent.mkdir()
        self.codex.symlink_to(self.home / 'unknown')
        self.assertTrue(self.run_rules()['conflicts'])
        self.assertFalse(self.agy.exists())

    def test_failed_second_write_restores_original(self):
        self.agy.parent.mkdir()
        body = b'previous home rules\n'
        content = rules.header('home', 'agy', body) + b'\n' + body
        self.agy.write_bytes(content)
        real_link = os.link
        def fail(src, dst):
            if dst == self.agy:
                raise OSError('simulated')
            real_link(src, dst)
        with patch('os.link', side_effect=fail):
            with self.assertRaises(OSError):
                self.run_rules(profile='home')
        self.assertFalse(self.codex.exists())
        self.assertEqual(self.agy.read_bytes(), content)

    def test_routing_migration_preserves_naming_and_authority(self):
        folder = self.home / '.gemini/config/rules'
        folder.mkdir(parents=True)
        old = folder / 'test-routing.md'
        old.write_bytes(b'legacy')
        keep = folder / 'conversation-naming.md'
        keep.write_bytes(b'numbering')
        role = self.home / '.codex/agents/scope-reviewer.toml'
        role.parent.mkdir(parents=True)
        role.write_bytes(b'read-only')
        with patch.dict(rules.ROUTING, {'home': (old.name, rules.digest(b'legacy'))}):
            old.write_bytes(b'local')
            self.assertTrue(self.run_rules(profile='home')['conflicts'])
            self.assertFalse(self.codex.exists())
            old.write_bytes(b'legacy')
            backup = Path(self.run_rules(profile='home')['backup'])
            self.assertFalse(old.exists())
            self.assertEqual(keep.read_bytes(), b'numbering')
            self.assertEqual(role.read_bytes(), b'read-only')
            rules.restore(self.home, backup)
            self.assertEqual(old.read_bytes(), b'legacy')
            self.assertFalse(self.agy.exists())

    def test_upgrade_requires_intact_body_and_profile(self):
        self.run_rules()
        old = self.codex.read_bytes()
        body = old.partition(b'\n')[2] + b'edit'
        self.codex.write_bytes(rules.header('work', 'codex', body) + b'\n' + body)
        self.assertEqual(self.run_rules('plan')['pending'], ['codex'])
        self.run_rules()
        self.assertEqual(self.codex.read_bytes(), old)
        self.codex.write_bytes(old + b'local edit')
        self.assertTrue(self.run_rules()['conflicts'])
