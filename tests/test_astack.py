import json
import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/astack"
SOURCE = PLUGIN / "upstream/pstack"
DAILY = {
    "architect", "benchmark-checklist", "blast-radius", "how", "why", "tdd",
    "principle-fix-root-causes", "principle-laziness-protocol", "principle-prove-it-works",
    "principle-test-behavior-not-implementation", "technical-writing", "typescript-best-practices",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


class AstackTest(unittest.TestCase):
    def test_source(self):
        lock = read_json(PLUGIN / "source-lock.json")
        subprocess.run([sys.executable, str(ROOT / "scripts/sync_pstack.py")], check=True)
        for manifest in ("plugin.json", ".cursor-plugin/plugin.json"):
            self.assertEqual(read_json(SOURCE / manifest)["version"], lock["version"])
        self.assertEqual(len(list((SOURCE / "skills/poteto-mode/playbooks").glob("*.md"))), 22)
        self.assertTrue((SOURCE / "skills/poteto-mode/playbooks/eval.md").is_file())

    def test_marketplace(self):
        marketplace = read_json(ROOT / ".agents/plugins/marketplace.json")
        entry = next(p for p in marketplace["plugins"] if p["name"] == "astack")
        self.assertEqual(ROOT / entry["source"]["path"], PLUGIN)
        codex = read_json(PLUGIN / ".codex-plugin/plugin.json")
        public = read_json(PLUGIN / "plugin.json")
        for key in ("name", "version", "license"):
            self.assertEqual(codex[key], public[key])
        self.assertEqual(codex["name"], entry["name"])
        self.assertEqual(PLUGIN / codex["skills"], PLUGIN / "skills")

    def test_skill_selection_and_links(self):
        originals = {p.parent.name for p in SOURCE.glob("skills/*/SKILL.md")}
        entries = {p.parent.name: p for p in PLUGIN.glob("skills/**/SKILL.md")}
        self.assertEqual(len(originals), 60)
        self.assertEqual(set(entries), originals - {"make-bot-ui"})
        for name, path in entries.items():
            with self.subTest(skill=name):
                text = path.read_text(encoding="utf-8")
                header, body = text.split("\n---\n", 1)
                self.assertIn("name: " + name, header.splitlines())
                self.assertEqual("disable-model-invocation: true" in header, name not in DAILY)
                policy = (path.parent / "agents/openai.yaml").read_text()
                self.assertIn("allow_implicit_invocation: " + str(name in DAILY).lower(), policy)
                links = {(path.parent / link).resolve() for link in re.findall(r"\]\(([^)]+)\)", body)}
                self.assertIn(PLUGIN / "docs/harness/codex.md", links)
                for link in links:
                    self.assertTrue(link.is_file(), link)
                original = SOURCE / "skills" / name / "SKILL.md"
                if name in {"no-comments", "setup-pstack"}:
                    self.assertNotIn(original, links)
                else:
                    self.assertIn(original, links)
