import hashlib
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import link  # noqa: E402


class LinkScriptTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        self.home = self.root / "home"
        (self.repo / "global").mkdir(parents=True)
        (self.repo / "global" / "AGENTS.md").write_text("managed agents\n")
        for name in link.AGENT_NAMES:
            path = self.repo / "agents" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("model = 'test'\n")
        for name in link.SKILL_NAMES:
            path = self.repo / "skills" / name
            path.mkdir(parents=True)
            (path / "SKILL.md").write_text("# %s\n" % name)

    def tearDown(self):
        self.temp.cleanup()

    def run_apply(self, **kwargs):
        return link.run(self.home, True, repo=self.repo, **kwargs)

    def target(self, relative):
        return self.home / relative

    def test_global_skill_scope(self):
        self.run_apply()
        expected = {
            ".agents": {"archify", "impeccable", "shadcn"},
            ".codex": {"business-code-comments", "closeout-and-archive-task", "codebase-statistics"},
        }
        for base, names in expected.items():
            self.assertEqual({p.name for p in (self.home / base / "skills").iterdir()}, names)

    def test_missing_targets_are_linked(self):
        result = self.run_apply()
        self.assertEqual(11, result["summary"]["created"])
        self.assertTrue(self.target(".codex/AGENTS.md").is_symlink())
        self.assertTrue(self.target(".agents/skills/archify").is_symlink())

    def test_dry_run_does_not_create_home(self):
        result = link.run(self.home, False, repo=self.repo)
        self.assertEqual("dry-run", result["mode"])
        self.assertFalse(self.home.exists())

    def test_identical_directory_is_backed_up_then_replaced(self):
        source = self.repo / "skills" / "codebase-statistics"
        target = self.target(".codex/skills/codebase-statistics")
        target.parent.mkdir(parents=True)
        shutil.copytree(str(source), str(target))
        (target / "__pycache__").mkdir()
        (target / "__pycache__" / "runtime.pyc").write_bytes(b"ignored")

        result = self.run_apply()

        self.assertTrue(target.is_symlink())
        self.assertEqual(1, result["summary"]["replaced"])
        self.assertTrue(Path(result["backup"]).is_dir())

    def test_repeat_apply_is_idempotent(self):
        self.run_apply()
        result = self.run_apply()
        self.assertEqual({"created": 0, "replaced": 0, "managed": 11}, result["summary"])
        self.assertIsNone(result["backup"])

    def test_any_conflict_prevents_all_writes(self):
        conflict = self.target(".codex/AGENTS.md")
        conflict.parent.mkdir(parents=True)
        conflict.write_text("different local rule\n")

        result = self.run_apply()

        self.assertEqual(1, len(result["conflicts"]))
        self.assertFalse(self.target(".codex/agents/bounded-worker.toml").exists())
        self.assertFalse((self.home / ".codex/personalization-backups").exists())

    def test_agents_can_only_be_replaced_with_matching_hash(self):
        target = self.target(".codex/AGENTS.md")
        target.parent.mkdir(parents=True)
        target.write_text("known previous rule\n")
        digest = hashlib.sha256(target.read_bytes()).hexdigest()

        rejected = self.run_apply(replace_agents_hash="0" * 64)
        self.assertTrue(rejected["conflicts"])
        accepted = self.run_apply(replace_agents_hash=digest)
        self.assertTrue(target.is_symlink())
        self.assertEqual(1, accepted["summary"]["replaced"])

    def test_override_and_unknown_symlink_are_refused(self):
        override = self.target(".codex/AGENTS.override.md")
        override.parent.mkdir(parents=True)
        override.write_text("local override\n")
        self.assertTrue(self.run_apply()["conflicts"])
        override.unlink()

        target = self.target(".codex/AGENTS.md")
        os.symlink(str(self.root / "elsewhere"), str(target))
        self.assertTrue(self.run_apply()["conflicts"])

    def test_source_with_escaping_symlink_is_refused_before_writes(self):
        os.symlink(str(self.root / "outside"), str(self.repo / "skills" / "codebase-statistics" / "escape"))
        result = self.run_apply()
        self.assertTrue(result["conflicts"])
        self.assertFalse(self.target(".codex/AGENTS.md").exists())

    def test_failure_restores_moved_item_and_removes_created_links(self):
        original = self.target(".codex/AGENTS.md")
        original.parent.mkdir(parents=True)
        original.write_text("managed agents\n")
        real_symlink = os.symlink
        calls = []

        def fail_after_first(source, destination):
            calls.append(destination)
            if len(calls) == 2:
                raise OSError("simulated link failure")
            return real_symlink(source, destination)

        with mock.patch.object(link.os, "symlink", side_effect=fail_after_first):
            with self.assertRaises(OSError):
                self.run_apply()

        self.assertFalse(self.target(".codex/AGENTS.md").is_symlink())
        self.assertEqual("managed agents\n", original.read_text())
        self.assertFalse(self.target(".codex/agents/bounded-worker.toml").exists())


if __name__ == "__main__":
    unittest.main()
